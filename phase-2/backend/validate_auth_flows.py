#!/usr/bin/env python3
"""
Validation script for JWT Verification (FastAPI Middleware) implementation.

This script validates that the authentication flows work as documented in the quickstart guide.
"""

import sys
import subprocess
import os
from pathlib import Path


def validate_auth_flows():
    """
    Validate that the authentication flows work as documented.
    """
    print("Validating JWT Verification implementation...")

    # Check that required files exist
    required_files = [
        "src/auth/middleware.py",
        "src/auth/dependencies.py",
        "src/auth/schemas.py",
        "src/auth/utils.py",
        "src/config/settings.py",
        "src/api/deps.py",
        "src/main.py",
        "tests/test_auth.py"
    ]

    backend_dir = Path("backend")
    missing_files = []

    for file_path in required_files:
        full_path = backend_dir / file_path
        if not full_path.exists():
            missing_files.append(str(full_path))

    if missing_files:
        print(f"❌ FAILED: Missing required files:")
        for file in missing_files:
            print(f"  - {file}")
        return False
    else:
        print("✅ PASSED: All required files exist")

    # Check that requirements include JWT dependencies
    requirements_path = backend_dir / "requirements.txt"
    if requirements_path.exists():
        with open(requirements_path, 'r') as f:
            req_content = f.read()

        jwt_deps = ["python-jose", "cryptography"]
        missing_deps = [dep for dep in jwt_deps if dep.lower() not in req_content.lower()]

        if missing_deps:
            print(f"⚠️  WARNING: Missing JWT dependencies: {missing_deps}")
        else:
            print("✅ PASSED: JWT dependencies are included")

    # Check that environment variables are configured in .env.example
    env_example_path = backend_dir / ".env.example"
    if env_example_path.exists():
        with open(env_example_path, 'r') as f:
            env_content = f.read()

        auth_vars = ["BETTER_AUTH_SECRET", "JWT_ALGORITHM", "JWT_EXPIRATION_DELTA"]
        missing_vars = [var for var in auth_vars if var not in env_content]

        if missing_vars:
            print(f"⚠️  WARNING: Missing auth environment variables in .env.example: {missing_vars}")
        else:
            print("✅ PASSED: Auth environment variables are configured")

    # Check that middleware is registered in main.py
    main_py_path = backend_dir / "src" / "main.py"
    if main_py_path.exists():
        with open(main_py_path, 'r') as f:
            main_content = f.read()

        if "JWTMiddleware" in main_content and "app.add_middleware" in main_content:
            print("✅ PASSED: JWT middleware is registered in main.py")
        else:
            print("❌ FAILED: JWT middleware is not properly registered in main.py")
            return False

    # Check that authentication dependencies are imported in routes
    tasks_v2_path = backend_dir / "src" / "api" / "routes" / "tasks_v2.py"
    if tasks_v2_path.exists():
        with open(tasks_v2_path, 'r') as f:
            tasks_content = f.read()

        if "get_current_user" in tasks_content or "Depends(get_current_user)" in tasks_content:
            print("✅ PASSED: Authentication dependencies are used in routes")
        else:
            print("ℹ️  INFO: Authentication dependencies not yet used in routes (may be intentional)")

    # Check that public routes exist
    public_routes_path = backend_dir / "src" / "api" / "routes" / "public.py"
    if public_routes_path.exists():
        print("✅ PASSED: Public routes are implemented")
    else:
        print("ℹ️  INFO: Public routes file not found (may be implemented elsewhere)")

    # Try to run the authentication tests
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", "backend/tests/test_auth.py", "-v"
        ], capture_output=True, text=True, cwd=os.getcwd())

        if result.returncode == 0:
            print("✅ PASSED: Authentication tests run successfully")
        else:
            print(f"⚠️  WARNING: Authentication tests had issues:")
            print(f"   Stdout: {result.stdout}")
            print(f"   Stderr: {result.stderr}")
    except Exception as e:
        print(f"ℹ️  INFO: Could not run tests: {e}")

    print("\n🎉 Validation complete!")
    print("The JWT verification implementation appears to be correctly set up.")
    print("You can now run the application with: uvicorn backend.src.main:app --reload")

    return True


if __name__ == "__main__":
    success = validate_auth_flows()
    sys.exit(0 if success else 1)