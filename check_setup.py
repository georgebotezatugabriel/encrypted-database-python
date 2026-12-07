"""Environment and dependency verification script for EncryptedDatabase."""

import importlib.util
import shutil
import sqlite3
import sys
from pathlib import Path

MIN_PYTHON = (3, 10)
REQUIRED_PACKAGES = ["cryptography", "pytest", "flake8", "black"]
REQUIRED_DIRS = ["src", "tests", "storage", "keys"]


def check_python_version() -> bool:
    """Verify that the active Python version meets the minimum requirement."""
    current = sys.version_info[:2]
    ok = current >= MIN_PYTHON
    status = "OK" if ok else "FAIL"
    print(
        f"[{status}] Python version: {current[0]}.{current[1]} "
        f"(required >= {MIN_PYTHON[0]}.{MIN_PYTHON[1]})"
    )
    return ok


def check_virtual_env() -> bool:
    """Verify that the script runs inside an active virtual environment."""
    in_venv = sys.prefix != sys.base_prefix
    status = "OK" if in_venv else "WARN"
    print(f"[{status}] Virtual environment active: {in_venv}")
    return in_venv


def check_git() -> bool:
    """Verify that Git is installed and available in PATH."""
    git_path = shutil.which("git")
    ok = git_path is not None
    status = "OK" if ok else "FAIL"
    print(f"[{status}] Git installed: {git_path or 'Not found'}")
    return ok


def check_sqlite() -> bool:
    """Verify that SQLite3 is available and functional."""
    try:
        version = sqlite3.sqlite_version
        print(f"[OK] SQLite3 available: v{version}")
        return True
    except Exception as exc:
        print(f"[FAIL] SQLite3 error: {exc}")
        return False


def check_packages() -> bool:
    """Verify that all required third-party Python packages are installed."""
    all_ok = True
    for pkg in REQUIRED_PACKAGES:
        found = importlib.util.find_spec(pkg) is not None
        status = "OK" if found else "FAIL"
        state = "Installed" if found else "Missing"
        print(f"[{status}] Package '{pkg}': {state}")
        if not found:
            all_ok = False
    return all_ok


def check_directories() -> bool:
    """Verify that the required project directories exist."""
    root = Path(__file__).resolve().parent
    all_ok = True
    for directory in REQUIRED_DIRS:
        exists = (root / directory).is_dir()
        status = "OK" if exists else "FAIL"
        state = "Exists" if exists else "Missing"
        print(f"[{status}] Directory '{directory}/': {state}")
        if not exists:
            all_ok = False
    return all_ok


def main() -> int:
    """Run all environment checks and return exit code."""
    print("=== EncryptedDatabase Environment Check ===\n")
    results = [
        check_python_version(),
        check_virtual_env(),
        check_git(),
        check_sqlite(),
        check_packages(),
        check_directories(),
    ]
    print("\n===========================================")
    if all(results):
        print("All checks passed! Environment is ready.")
        return 0
    print("Some checks failed. Fix the issues above before starting.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
