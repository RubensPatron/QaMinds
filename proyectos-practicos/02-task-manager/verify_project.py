#!/usr/bin/env python3
"""
Task Manager Mobile - Project Verification Script
Validates all implemented components and provides status report
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path


class ProjectVerifier:
    """Comprehensive project verification and validation"""

    def __init__(self, project_root):
        self.project_root = Path(project_root)
        self.results = {
            "timestamp": datetime.now().isoformat(),
            "project_status": "unknown",
            "components": {},
            "tests": {},
            "infrastructure": {},
            "summary": {},
        }

    def run_verification(self):
        """Run complete project verification"""
        print("Task Manager Mobile - Project Verification")
        print("=" * 60)

        # Verify project structure
        self.verify_project_structure()

        # Verify backend components
        self.verify_backend_components()

        # Verify testing framework
        self.verify_testing_framework()

        # Verify infrastructure
        self.verify_infrastructure()

        # Verify dependencies
        self.verify_dependencies()

        # Generate summary
        self.generate_summary()

        # Print results
        self.print_verification_results()

        return self.results

    def verify_project_structure(self):
        """Verify essential project structure"""
        print("\nVerifying Project Structure...")

        structure = {
            "backend/": [
                "app.py",
                "models.py",
                "routes.py",
                "database.py",
                "utils.py",
                "health.py",
            ],
            "tests/": ["conftest.py"],
            "tests/api/": ["test_tasks.py"],
            "features/": [],
            "features/api/": ["task_management.feature", "category_management.feature"],
            "features/steps/": ["api_steps.py"],
            "config/": [],
            "docs/": ["README.md", "API.md"],
        }

        structure_status = {}

        for directory, files in structure.items():
            dir_path = self.project_root / directory
            structure_status[directory] = {"exists": dir_path.exists(), "files": {}}

            if dir_path.exists():
                for file in files:
                    file_path = dir_path / file
                    structure_status[directory]["files"][file] = file_path.exists()

        self.results["components"]["structure"] = structure_status

        # Print status
        for directory, status in structure_status.items():
            status_icon = "[OK]" if status["exists"] else "[MISSING]"
            print(f"  {status_icon} {directory}")

            for file, exists in status["files"].items():
                file_icon = "[OK]" if exists else "[MISSING]"
                print(f"    {file_icon} {file}")

    def verify_backend_components(self):
        """Verify backend API components"""
        print("\n🚀 Verifying Backend Components...")

        backend_path = self.project_root / "backend"
        components = {
            "app.py": self.check_flask_app,
            "models.py": self.check_database_models,
            "routes.py": self.check_api_routes,
            "database.py": self.check_database_config,
            "utils.py": self.check_utilities,
            "health.py": self.check_health_endpoints,
        }

        backend_status = {}

        for component, checker in components.items():
            file_path = backend_path / component
            if file_path.exists():
                try:
                    status = checker(file_path)
                    backend_status[component] = {
                        "exists": True,
                        "valid": status["valid"],
                        "details": status.get("details", []),
                    }
                except Exception as e:
                    backend_status[component] = {
                        "exists": True,
                        "valid": False,
                        "error": str(e),
                    }
            else:
                backend_status[component] = {"exists": False, "valid": False}

        self.results["components"]["backend"] = backend_status

        # Print status
        for component, status in backend_status.items():
            if status["exists"]:
                if status["valid"]:
                    print(f"  ✅ {component} - Valid")
                else:
                    err = status.get("error", "Unknown error")
                    print(f"  ❌ {component} - Invalid ({err})")
            else:
                print(f"  ❌ {component} - Missing")

    def verify_testing_framework(self):
        """Verify testing components"""
        print("\n🧪 Verifying Testing Framework...")

        testing_components = {
            "pytest_config": self.project_root / "pytest.ini",
            "unit_tests": self.project_root / "tests" / "api" / "test_tasks.py",
            "bdd_features": self.project_root / "features" / "api",
            "step_definitions": self.project_root
            / "features"
            / "steps"
            / "api_steps.py",
        }

        testing_status = {}

        for component, path in testing_components.items():
            if path.exists():
                if path.is_file():
                    # Check file content
                    content = path.read_text(encoding="utf-8")
                    testing_status[component] = {
                        "exists": True,
                        "lines": len(content.splitlines()),
                        "valid": len(content.strip()) > 0,
                    }
                else:
                    # Check directory
                    files = list(path.glob("*.feature"))
                    testing_status[component] = {
                        "exists": True,
                        "files_count": len(files),
                        "valid": len(files) > 0,
                    }
            else:
                testing_status[component] = {"exists": False, "valid": False}

        self.results["tests"] = testing_status

        # Print status
        for component, status in testing_status.items():
            if status["exists"] and status["valid"]:
                details = ""
                if "lines" in status:
                    details = f" ({status['lines']} lines)"
                elif "files_count" in status:
                    details = f" ({status['files_count']} feature files)"
                print(f"  ✅ {component.replace('_', ' ').title()}{details}")
            else:
                state = "Missing" if not status["exists"] else "Invalid"
                name = component.replace("_", " ").title()
                print(f"  ❌ {name} - {state}")

    def verify_infrastructure(self):
        """Verify infrastructure components"""
        print("\n🏗️ Verifying Infrastructure...")

        infra_files = {
            "dockerfile": self.project_root / "Dockerfile",
            "docker_compose": self.project_root / "docker-compose.yml",
            "gitlab_ci": self.project_root / ".gitlab-ci.yml",
            "requirements": self.project_root / "requirements.txt",
        }

        infra_status = {}

        for component, path in infra_files.items():
            if path.exists():
                content = path.read_text(encoding="utf-8")
                infra_status[component] = {
                    "exists": True,
                    "lines": len(content.splitlines()),
                    "valid": len(content.strip()) > 0,
                }
            else:
                infra_status[component] = {"exists": False, "valid": False}

        self.results["infrastructure"] = infra_status

        # Print status
        for component, status in infra_status.items():
            if status["exists"] and status["valid"]:
                name = component.replace("_", " ").title()
                print(f"  ✅ {name} ({status['lines']} lines)")
            else:
                print(f"  ❌ {component.replace('_', ' ').title()} - Missing")

    def verify_dependencies(self):
        """Verify Python dependencies"""
        print("\n📦 Verifying Dependencies...")

        requirements_file = self.project_root / "requirements.txt"
        if not requirements_file.exists():
            print("  ❌ requirements.txt not found")
            return

        try:
            content = requirements_file.read_text(encoding="utf-8")
            dependencies = [
                line.strip()
                for line in content.splitlines()
                if line.strip() and not line.startswith("#")
            ]

            essential_deps = [
                "flask",
                "sqlalchemy",
                "flask-cors",
                "pytest",
                "behave",
                "requests",
            ]

            found_deps = []
            for dep in essential_deps:
                if any(dep.lower() in line.lower() for line in dependencies):
                    found_deps.append(dep)
                    print(f"  ✅ {dep}")
                else:
                    print(f"  ❌ {dep} - Missing")

            self.results["dependencies"] = {
                "total": len(dependencies),
                "essential_found": len(found_deps),
                "essential_missing": len(essential_deps) - len(found_deps),
            }

        except Exception as e:
            print(f"  ❌ Error reading dependencies: {e}")

    def check_flask_app(self, file_path):
        """Check Flask app configuration"""
        content = file_path.read_text(encoding="utf-8")
        checks = [
            "from flask import Flask",
            "from flask_cors import CORS",
            "create_task_manager_app",
            "CORS",
            "@app.route",
        ]

        found = [check for check in checks if check in content]
        return {"valid": len(found) >= 4, "details": found}

    def check_database_models(self, file_path):
        """Check database models"""
        content = file_path.read_text(encoding="utf-8")
        checks = [
            "class Task",
            "class Category",
            "SQLAlchemy",
            "db.Model",
            "Priority",
            "Status",
        ]

        found = [check for check in checks if check in content]
        return {"valid": len(found) >= 5, "details": found}

    def check_api_routes(self, file_path):
        """Check API routes"""
        content = file_path.read_text(encoding="utf-8")
        checks = ["@api.route", "GET", "POST", "PUT", "DELETE", "/tasks", "/categories"]

        found = [check for check in checks if check in content]
        return {"valid": len(found) >= 6, "details": found}

    def check_database_config(self, file_path):
        """Check database configuration"""
        content = file_path.read_text(encoding="utf-8")
        checks = ["SQLAlchemy", "create_app", "init_database", "sqlite"]

        found = [check for check in checks if check in content]
        return {"valid": len(found) >= 3, "details": found}

    def check_utilities(self, file_path):
        """Check utility functions"""
        content = file_path.read_text(encoding="utf-8")
        checks = ["validate", "def", "try:", "except"]

        found = [check for check in checks if check in content]
        return {"valid": len(found) >= 3, "details": found}

    def check_health_endpoints(self, file_path):
        """Check health check endpoints"""
        content = file_path.read_text(encoding="utf-8")
        checks = ["health", "@health_bp.route", "/health", "/ready", "/metrics"]

        found = [check for check in checks if check in content]
        return {"valid": len(found) >= 4, "details": found}

    def generate_summary(self):
        """Generate project summary"""
        backend_valid = sum(
            1
            for comp in self.results["components"]["backend"].values()
            if comp.get("valid", False)
        )
        backend_total = len(self.results["components"]["backend"])

        tests_valid = sum(
            1 for comp in self.results["tests"].values() if comp.get("valid", False)
        )
        tests_total = len(self.results["tests"])

        infra_valid = sum(
            1
            for comp in self.results["infrastructure"].values()
            if comp.get("valid", False)
        )
        infra_total = len(self.results["infrastructure"])

        # Calculate overall completion percentage
        total_components = backend_total + tests_total + infra_total
        valid_components = backend_valid + tests_valid + infra_valid
        completion_percentage = (
            (valid_components / total_components) * 100 if total_components > 0 else 0
        )

        self.results["summary"] = {
            "completion_percentage": round(completion_percentage, 1),
            "backend_completion": f"{backend_valid}/{backend_total}",
            "testing_completion": f"{tests_valid}/{tests_total}",
            "infrastructure_completion": f"{infra_valid}/{infra_total}",
            "project_status": self.get_project_status(completion_percentage),
        }

    def get_project_status(self, completion_percentage):
        """Get project status based on completion percentage"""
        if completion_percentage >= 90:
            return "excellent"
        elif completion_percentage >= 75:
            return "good"
        elif completion_percentage >= 50:
            return "fair"
        else:
            return "needs_work"

    def print_verification_results(self):
        """Print final verification results"""
        print("\n" + "=" * 60)
        print("📊 PROJECT VERIFICATION SUMMARY")
        print("=" * 60)

        summary = self.results["summary"]

        # Status icon
        status_icons = {
            "excellent": "🟢",
            "good": "🟡",
            "fair": "🟠",
            "needs_work": "🔴",
        }

        status = summary["project_status"]
        icon = status_icons.get(status, "⚪")

        print(f"📈 Overall Completion: {summary['completion_percentage']}% {icon}")
        print(f"🚀 Backend: {summary['backend_completion']}")
        print(f"🧪 Testing: {summary['testing_completion']}")
        print(f"🏗️ Infrastructure: {summary['infrastructure_completion']}")
        print(f"📊 Project Status: {status.replace('_', ' ').title()}")

        # Recommendations
        print("\n💡 RECOMMENDATIONS:")
        if summary["completion_percentage"] >= 90:
            print("  ✅ Project is ready for production deployment!")
            print("  ✅ Consider adding mobile app implementation next")
        elif summary["completion_percentage"] >= 75:
            print("  ⚡ Project is in good shape")
            print("  📝 Consider completing remaining components")
        else:
            print("  🔧 Several components need attention")
            print("  📋 Focus on completing core backend and testing components first")

        # Next steps
        print("\n🎯 NEXT STEPS:")
        print("  1. 📱 Implement Android mobile app (APK)")
        print("  2. 🤖 Add Appium mobile testing")
        print("  3. 🔄 Complete CI/CD pipeline testing")
        print("  4. 📚 Enhance documentation")

        print("=" * 60)


def main():
    """Main verification function"""
    if len(sys.argv) > 1:
        project_root = sys.argv[1]
    else:
        project_root = os.path.dirname(os.path.abspath(__file__))

    verifier = ProjectVerifier(project_root)
    results = verifier.run_verification()

    # Save results to file
    results_file = Path(project_root) / "verification_results.json"
    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\n💾 Results saved to: {results_file}")

    return results["summary"]["completion_percentage"]


if __name__ == "__main__":
    completion = main()
    sys.exit(0 if completion >= 75 else 1)
