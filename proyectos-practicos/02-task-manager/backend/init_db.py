#!/usr/bin/env python3
# Task Manager API - Database Initialization Script
# Standalone script to initialize the database with sample data

import os
import sys

# Add the backend directory to the Python path
backend_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, backend_dir)

from database import create_app, init_database  # noqa: E402


def main():
    """Initialize the Task Manager database"""
    print("🗃️  Task Manager Database Initialization")
    print("=" * 50)

    try:
        # Create Flask app
        app = create_app()

        # Check if database already exists
        db_path = os.path.join(backend_dir, "task_manager.db")
        if os.path.exists(db_path):
            print(f"⚠️  Database already exists at: {db_path}")
            response = input("Do you want to recreate it? (y/N): ").strip().lower()
            if response not in ["y", "yes"]:
                print("ℹ️  Database initialization cancelled")
                return

            # Backup existing database
            backup_path = f"{db_path}.backup"
            try:
                os.rename(db_path, backup_path)
                print(f"📦 Existing database backed up to: {backup_path}")
            except OSError as e:
                print(f"⚠️  Could not backup existing database: {e}")

        # Initialize database
        init_database(app)

        print("\n🎉 Database initialization completed successfully!")
        print(f"📍 Database location: {db_path}")
        print("\n📊 You can now:")
        print("   1. Start the API server: python app.py")
        print("   2. Run tests: pytest tests/")
        print("   3. View API at: http://localhost:5000/api/health")

    except Exception as e:
        print(f"\n❌ Database initialization failed: {e}")
        print("\n🔧 Troubleshooting:")
        print(
            "   1. Check if all dependencies are installed:"
            " pip install -r requirements.txt"
        )
        print("   2. Ensure you're in the correct directory")
        print("   3. Check file permissions")
        sys.exit(1)


if __name__ == "__main__":
    main()
