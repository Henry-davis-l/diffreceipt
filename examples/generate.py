"""Write a synthetic sample report to stdout without touching another repo."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

cli = Path(__file__).resolve().parents[1] / "diffreceipt.py"
with TemporaryDirectory() as temporary:
    root = Path(temporary)

    def git(*args):
        subprocess.run(["git", *args], check=True, cwd=root)

    def write(path, content):
        (root / path).write_bytes(content.encode("utf-8"))

    git("init", "-q")
    git("config", "user.name", "DiffReceipt Demo")
    git("config", "user.email", "demo@example.invalid")
    git("config", "core.hooksPath", ".git/no-hooks")
    git("config", "commit.gpgsign", "false")
    git("config", "core.autocrlf", "false")
    write("app.py", "def greet(name):\n    return 'Hello ' + name\n")
    git("add", "--", "app.py")
    git("commit", "-qm", "Initial")
    write("app.py", "def greet(name):\n    return 'Hello, ' + name.strip()\n")
    write("generated.json", '{"synthetic":"' + "x" * 4000 + '"}\n')
    write(".env", "DEMO=placeholder\n")
    git("add", "--", "app.py", "generated.json", ".env")
    write("app.py", "def greet(name):\n    return 'Hello, ' + name.strip() + '!'\n")
    write("test_app.py", "from app import greet\nassert greet('Ada') == 'Hello, Ada!'\n")
    subprocess.run([sys.executable, str(cli), "--repo", str(root), "--max-bytes", "500"], check=True)
