#!/usr/bin/env python3
"""
Task Manager Mobile - Quick Start Script
Easy project initialization and execution
"""

import subprocess
import sys
from pathlib import Path


def run_command(command, description, cwd=None, check=True):
    """Execute a command with description"""
    print(f"🔄 {description}...")
    try:
        if isinstance(command, str):
            result = subprocess.run(
                command,
                shell=True,
                cwd=cwd,
                check=check,
                capture_output=True,
                text=True,
            )
        else:
            result = subprocess.run(
                command, cwd=cwd, check=check, capture_output=True, text=True
            )

        if result.stdout:
            print(f"   {result.stdout.strip()}")

        print(f"✅ {description} completed")
        return result

    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        if e.stdout:
            print(f"   stdout: {e.stdout}")
        if e.stderr:
            print(f"   stderr: {e.stderr}")
        if check:
            sys.exit(1)
        return e


def check_python_version():
    """Check Python version compatibility"""
    print("🐍 Checking Python version...")

    if sys.version_info < (3, 12):
        print("❌ Python 3.12+ is required")
        print(f"   Current version: {sys.version}")
        sys.exit(1)

    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} is compatible")


def install_dependencies(project_root):
    """Install Python dependencies"""
    requirements_file = project_root / "requirements.txt"

    if not requirements_file.exists():
        print("❌ requirements.txt not found")
        sys.exit(1)

    print("📦 Installing dependencies...")

    # Check if venv exists
    venv_path = project_root / "venv"
    if not venv_path.exists():
        print("🔧 Creating virtual environment...")
        subprocess.run(
            [sys.executable, "-m", "venv", "venv"], cwd=project_root, check=True
        )
        print("✅ Virtual environment created")

    # Determine activation script
    if sys.platform == "win32":
        pip_executable = venv_path / "Scripts" / "pip.exe"
    else:
        pip_executable = venv_path / "bin" / "pip"

    # Install dependencies
    if pip_executable.exists():
        run_command(
            [str(pip_executable), "install", "-r", "requirements.txt"],
            "Installing dependencies",
            cwd=project_root,
        )
    else:
        print("⚠️  Using system pip")
        run_command(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            "Installing dependencies",
            cwd=project_root,
        )


def initialize_database(project_root):
    """Initialize database"""
    backend_dir = project_root / "backend"
    db_file = backend_dir / "task_manager.db"

    if db_file.exists():
        print("📦 Database already exists")
        return

    print("🗄️ Initializing database...")

    init_script = backend_dir / "init_db.py"
    if init_script.exists():
        run_command(
            [sys.executable, "init_db.py"], "Initializing database", cwd=backend_dir
        )
    else:
        print("⚠️  init_db.py not found, database will be created on first run")


def run_tests(project_root):
    """Run project tests"""
    print("🧪 Running tests...")

    # Unit tests
    if (project_root / "tests").exists():
        run_command(
            [sys.executable, "-m", "pytest", "tests/", "-v"],
            "Running unit tests",
            cwd=project_root,
            check=False,
        )

    # BDD tests (require API to be running)
    if (project_root / "features").exists():
        print("   BDD tests require API to be running")
        print("   Run 'behave features/api/' after starting the API")


def start_api_server(project_root):
    """Start the API server"""
    backend_dir = project_root / "backend"
    app_file = backend_dir / "app.py"

    if not app_file.exists():
        print("❌ app.py not found in backend/")
        sys.exit(1)

    print("🚀 Starting Task Manager API...")
    print("   API will be available at: http://localhost:5000")
    print("   Health check: http://localhost:5000/api/health")
    print("   Press Ctrl+C to stop the server")
    print("-" * 50)

    try:
        subprocess.run([sys.executable, "app.py"], cwd=backend_dir)
    except KeyboardInterrupt:
        print("\n👋 API server stopped")


def show_help():
    """Show help information"""
    help_text = """
🎯 Task Manager Mobile - Quick Start Script

USAGE:
    python quickstart.py [command]

COMMANDS:
    setup       - Complete project setup (install deps, init db)
    install     - Install dependencies only
    init-db     - Initialize database only
    test        - Run all tests
    start       - Start API server
    verify      - Run project verification
    help        - Show this help message

EXAMPLES:
    python quickstart.py setup     # Complete setup
    python quickstart.py start     # Start API server
    python quickstart.py test      # Run tests

📚 For more information, see README.md
"""
    print(help_text)


def main():
    """Main quickstart function"""
    project_root = Path(__file__).parent

    print("🎯 Task Manager Mobile - Quick Start")
    print("=" * 50)

    # Get command
    command = sys.argv[1] if len(sys.argv) > 1 else "setup"

    if command == "help":
        show_help()
        return

    # Check Python version
    check_python_version()

    if command in ["setup", "install"]:
        install_dependencies(project_root)

    if command in ["setup", "init-db"]:
        initialize_database(project_root)

    if command == "test":
        run_tests(project_root)

    if command == "start":
        if command != "setup":
            print("⚠️  Assuming dependencies are installed")
        start_api_server(project_root)

    if command == "verify":
        verify_script = project_root / "verify_project.py"
        if verify_script.exists():
            run_command(
                [sys.executable, "verify_project.py"],
                "Running project verification",
                cwd=project_root,
            )
        else:
            print("❌ verify_project.py not found")

    if command == "setup":
        print("\n🎉 Setup completed successfully!")
        print("\n🚀 NEXT STEPS:")
        print("1. Start API server:    python quickstart.py start")
        print("2. Run tests:          python quickstart.py test")
        print("3. Verify project:     python quickstart.py verify")
        print("4. Read documentation: docs/README.md")


if __name__ == "__main__":
    main()
