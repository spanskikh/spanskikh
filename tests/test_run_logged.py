from __future__ import annotations

import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_SCRIPT = REPO_ROOT / "scripts" / "run_logged.sh"


def _copy_run_logged(tmp_path: Path) -> Path:
    scripts_dir = tmp_path / "scripts"
    scripts_dir.mkdir(parents=True, exist_ok=True)
    target = scripts_dir / "run_logged.sh"
    shutil.copy2(SOURCE_SCRIPT, target)
    return target


def test_run_logged_captures_streams_timestamps_and_exit_code(
    tmp_path: Path,
) -> None:
    target_script = _copy_run_logged(tmp_path)
    proc = subprocess.run(
        [
            str(target_script),
            "sample_probe",
            "--",
            sys.executable,
            "-c",
            (
                "import sys; print('OUT_LINE'); "
                "print('ERR_LINE', file=sys.stderr); sys.exit(7)"
            ),
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )

    assert proc.returncode == 7
    assert "OUT_LINE" in proc.stdout
    assert "ERR_LINE" in proc.stderr

    log_dir = tmp_path / "logs"
    out_files = list(log_dir.glob("*_sample_probe.stdout"))
    err_files = list(log_dir.glob("*_sample_probe.stderr"))
    all_files = list(log_dir.glob("*_sample_probe.log"))

    assert len(out_files) == 1
    assert len(err_files) == 1
    assert len(all_files) == 1
    assert not list(log_dir.glob("*.fifo"))

    assert "OUT_LINE" in out_files[0].read_text(encoding="utf-8")
    assert "ERR_LINE" in err_files[0].read_text(encoding="utf-8")

    combined = all_files[0].read_text(encoding="utf-8")
    assert "=== RUN START:" in combined
    assert "=== RUN END:" in combined
    assert "EXIT_CODE: 7" in combined
    assert combined.index("OUT_LINE") < combined.index("=== RUN END:")
    assert combined.index("ERR_LINE") < combined.index("=== RUN END:")


def test_run_logged_enforces_15_line_tail_summary_cap(tmp_path: Path) -> None:
    target_script = _copy_run_logged(tmp_path)
    proc = subprocess.run(
        [
            str(target_script),
            "noisy_task",
            "--",
            sys.executable,
            "-c",
            (
                "import sys; "
                "[print(f'out-{i:02d}') for i in range(1, 41)]; "
                "[print(f'err-{i:02d}', file=sys.stderr) for i in range(1, 26)]"
            ),
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )

    assert proc.returncode == 0
    assert "stdout truncated: showing last 15 of 40 lines" in proc.stdout
    assert "out-40" in proc.stdout
    assert "out-26" in proc.stdout
    assert "out-01" not in proc.stdout

    assert "stderr truncated: showing last 15 of 25 lines" in proc.stderr
    assert "err-25" in proc.stderr
    assert "err-11" in proc.stderr
    assert "err-01" not in proc.stderr

    log_dir = tmp_path / "logs"
    out_file = next(log_dir.glob("*_noisy_task.stdout"))
    err_file = next(log_dir.glob("*_noisy_task.stderr"))
    assert len(out_file.read_text(encoding="utf-8").splitlines()) == 40
    assert len(err_file.read_text(encoding="utf-8").splitlines()) == 25


def test_run_logged_max_lines_zero_and_non_numeric_fallback(
    tmp_path: Path,
) -> None:
    target_script = _copy_run_logged(tmp_path)

    # RUN_LOGGED_MAX_LINES=0 suppresses stream output while preserving full logs
    env_zero = os.environ.copy()
    env_zero["RUN_LOGGED_MAX_LINES"] = "0"
    proc_zero = subprocess.run(
        [
            str(target_script),
            "silent_cap",
            "--",
            sys.executable,
            "-c",
            (
                "import sys; print('HIDDEN' + '_OUT'); "
                "print('HIDDEN' + '_ERR', file=sys.stderr)"
            ),
        ],
        cwd=tmp_path,
        env=env_zero,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_zero.returncode == 0
    assert "HIDDEN_OUT" not in proc_zero.stdout
    assert "HIDDEN_ERR" not in proc_zero.stderr
    out_file = next((tmp_path / "logs").glob("*_silent_cap.stdout"))
    err_file = next((tmp_path / "logs").glob("*_silent_cap.stderr"))
    assert "HIDDEN_OUT" in out_file.read_text(encoding="utf-8")
    assert "HIDDEN_ERR" in err_file.read_text(encoding="utf-8")

    # Non-numeric value falls back safely to 15
    env_bad = os.environ.copy()
    env_bad["RUN_LOGGED_MAX_LINES"] = "not-a-number"
    proc_bad = subprocess.run(
        [
            str(target_script),
            "fallback_cap",
            "--",
            sys.executable,
            "-c",
            "[print(f'line-{i:02d}') for i in range(1, 21)]",
        ],
        cwd=tmp_path,
        env=env_bad,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_bad.returncode == 0
    assert "showing last 15 of 20 lines" in proc_bad.stdout
    assert "line-20" in proc_bad.stdout
    assert "line-01" not in proc_bad.stdout


def test_run_logged_empty_streams_and_command_not_found_127(
    tmp_path: Path,
) -> None:
    target_script = _copy_run_logged(tmp_path)

    # Empty stdout & stderr
    proc_empty = subprocess.run(
        [str(target_script), "empty_io", "--", sys.executable, "-c", "pass"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_empty.returncode == 0
    assert proc_empty.stderr == ""
    assert "EXIT_CODE: 0" in proc_empty.stdout
    assert next((tmp_path / "logs").glob("*_empty_io.stdout")).stat().st_size == 0
    assert next((tmp_path / "logs").glob("*_empty_io.stderr")).stat().st_size == 0

    # Command not found returns 127
    proc_127 = subprocess.run(
        [str(target_script), "missing_cmd", "--", "nonexistent_bin_xyz_999"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_127.returncode == 127
    assert "EXIT_CODE: 127" in proc_127.stdout
    err_log = next((tmp_path / "logs").glob("*_missing_cmd.stderr"))
    assert err_log.stat().st_size > 0


@pytest.mark.parametrize(
    ("raw_task", "expected_suffix"),
    [
        ("../escape", "_escape.stdout"),
        ("///", "_task.stdout"),
        ("..//a/b", "_a_b.stdout"),
    ],
)
def test_run_logged_sanitizes_task_name(
    tmp_path: Path, raw_task: str, expected_suffix: str
) -> None:
    target_script = _copy_run_logged(tmp_path)
    proc = subprocess.run(
        [str(target_script), raw_task, "--", sys.executable, "-c", "print('OK')"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0
    log_dir = tmp_path / "logs"
    matches = [p for p in log_dir.iterdir() if p.name.endswith(expected_suffix)]
    assert len(matches) == 1
    assert matches[0].resolve().parent == log_dir.resolve()


def test_run_logged_propagates_non_interactive_pager_env(
    tmp_path: Path,
) -> None:
    target_script = _copy_run_logged(tmp_path)
    env = os.environ.copy()
    env["PAGER"] = "less"
    env["GIT_PAGER"] = "less"
    env["GH_PAGER"] = "less"

    proc = subprocess.run(
        [
            str(target_script),
            "pager_check",
            "--",
            sys.executable,
            "-c",
            (
                "import os; print(os.environ['PAGER'], "
                "os.environ['GIT_PAGER'], os.environ['GH_PAGER'])"
            ),
        ],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0
    assert "cat cat cat" in proc.stdout


def test_run_logged_sigint_cleans_up_fifos(tmp_path: Path) -> None:
    target_script = _copy_run_logged(tmp_path)
    ready_file = tmp_path / "ready"
    proc = subprocess.Popen(
        [
            str(target_script),
            "sigint_probe",
            "--",
            sys.executable,
            "-c",
            (
                f"from pathlib import Path; import time; "
                f"Path({str(ready_file)!r}).write_text('1'); time.sleep(30)"
            ),
        ],
        cwd=tmp_path,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    )
    deadline = time.monotonic() + 5.0
    while not ready_file.exists() and time.monotonic() < deadline:
        time.sleep(0.05)
    assert ready_file.exists()

    os.killpg(proc.pid, signal.SIGINT)
    proc.communicate(timeout=10)
    assert proc.returncode != 0
    assert not list((tmp_path / "logs").glob("*.fifo"))


def test_run_logged_same_second_concurrency_no_collision(tmp_path: Path) -> None:
    target_script = _copy_run_logged(tmp_path)
    procs: list[subprocess.Popen[str]] = []
    for worker_id in range(4):
        procs.append(
            subprocess.Popen(
                [
                    str(target_script),
                    "same_task",
                    "--",
                    sys.executable,
                    "-c",
                    f"print('WORKER_{worker_id}_TOKEN')",
                ],
                cwd=tmp_path,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
        )

    for proc in procs:
        _, stderr = proc.communicate(timeout=30)
        assert proc.returncode == 0, stderr

    log_dir = tmp_path / "logs"
    out_files = sorted(log_dir.glob("*_same_task.stdout"))
    all_files = sorted(log_dir.glob("*_same_task.log"))
    assert len(out_files) == 4
    assert len(all_files) == 4
    assert not list(log_dir.glob("*.fifo"))

    seen_tokens: set[str] = set()
    for out_file in out_files:
        lines = [
            line.strip()
            for line in out_file.read_text(encoding="utf-8").splitlines()
        ]
        assert len(lines) == 1
        seen_tokens.add(lines[0])
    assert seen_tokens == {f"WORKER_{i}_TOKEN" for i in range(4)}


def test_run_logged_rejects_missing_separator(tmp_path: Path) -> None:
    target_script = _copy_run_logged(tmp_path)
    proc = subprocess.run(
        [str(target_script), "bad_usage", "echo", "hi"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 2
    assert "Usage:" in proc.stderr


def test_run_logged_direct_sigterm_terminates_child_and_cleans_fifos(
    tmp_path: Path,
) -> None:
    target_script = _copy_run_logged(tmp_path)
    ready_file = tmp_path / "ready_term"
    pid_file = tmp_path / "child.pid"
    proc = subprocess.Popen(
        [
            str(target_script),
            "sigterm_direct",
            "--",
            sys.executable,
            "-c",
            (
                "import os, time; from pathlib import Path; "
                f"Path({str(pid_file)!r}).write_text(str(os.getpid())); "
                f"Path({str(ready_file)!r}).write_text('1'); time.sleep(30)"
            ),
        ],
        cwd=tmp_path,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    )
    deadline = time.monotonic() + 5.0
    while not ready_file.exists() and time.monotonic() < deadline:
        time.sleep(0.05)
    assert ready_file.exists()
    child_pid = int(pid_file.read_text(encoding="utf-8").strip())

    start = time.monotonic()
    proc.terminate()
    proc.communicate(timeout=5)
    elapsed = time.monotonic() - start

    assert elapsed < 4.5
    assert proc.returncode in (143, -signal.SIGTERM)
    assert not list((tmp_path / "logs").glob("*.fifo"))
    with pytest.raises(ProcessLookupError):
        os.kill(child_pid, 0)


def test_run_logged_16_lines_no_trailing_newline_truncates_cleanly(
    tmp_path: Path,
) -> None:
    target_script = _copy_run_logged(tmp_path)
    proc = subprocess.run(
        [
            str(target_script),
            "no_newline_16",
            "--",
            sys.executable,
            "-c",
            (
                "import sys; "
                "sys.stdout.write('\\n'.join(f'line-{i:02d}' "
                "for i in range(1, 17)))"
            ),
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert "stdout truncated: showing last 15 of 16 lines" in proc.stdout
    assert "line-01" not in proc.stdout
    assert "line-02" in proc.stdout
    assert "line-16\n=== RUN END:" in proc.stdout

    combined = next((tmp_path / "logs").glob("*_no_newline_16.log")).read_text(
        encoding="utf-8"
    )
    assert "line-16\n=== RUN END:" in combined


def test_run_logged_fails_on_readonly_logs_and_tee_error(tmp_path: Path) -> None:
    target_script = _copy_run_logged(tmp_path)
    log_dir = tmp_path / "logs"
    log_dir.mkdir()
    log_dir.chmod(0o555)
    try:
        proc_ro = subprocess.run(
            [str(target_script), "ro_logs", "--", sys.executable, "-c", "print('OK')"],
            cwd=tmp_path,
            capture_output=True,
            text=True,
            check=False,
        )
    finally:
        log_dir.chmod(0o755)
    assert proc_ro.returncode != 0
    assert not list(log_dir.glob("*.fifo"))

    # Simulate tee write failure while child exits 0
    shim_bin = tmp_path / "shim_bin"
    shim_bin.mkdir()
    real_tee = shutil.which("tee")
    assert real_tee is not None
    tee_shim = shim_bin / "tee"
    tee_shim.write_text(
        "#!/usr/bin/env bash\n"
        'for arg in "$@"; do\n'
        '  if [[ "${arg}" == *.stdout ]]; then\n'
        "    cat >/dev/null\n"
        "    exit 1\n"
        "  fi\n"
        "done\n"
        f'exec "{real_tee}" "$@"\n',
        encoding="utf-8",
    )
    tee_shim.chmod(0o755)

    env = os.environ.copy()
    env["PATH"] = f"{shim_bin}:{env['PATH']}"
    proc_tee = subprocess.run(
        [str(target_script), "tee_fail", "--", sys.executable, "-c", "print('OK')"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_tee.returncode != 0
    assert "tee log capture failed" in proc_tee.stderr
    assert not list(log_dir.glob("*.fifo"))
