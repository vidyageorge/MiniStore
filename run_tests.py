"""
Quick test execution script for MiniStore automation.

This script provides an easy way to run common test scenarios
without remembering complex pytest commands.
"""

import sys
import subprocess
import argparse
from pathlib import Path


def run_command(command: str, description: str) -> int:
    """
    Execute shell command and display results.
    
    Args:
        command: Command to execute
        description: Description of what the command does
        
    Returns:
        int: Command exit code
    """
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*60}\n")
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=False
        )
        return result.returncode
    except Exception as error:
        print(f"Error executing command: {error}")
        return 1


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(
        description="MiniStore Test Automation - Quick Run Script"
    )
    
    parser.add_argument(
        "--smoke",
        action="store_true",
        help="Run smoke tests only"
    )
    
    parser.add_argument(
        "--login",
        action="store_true",
        help="Run login tests only"
    )
    
    parser.add_argument(
        "--product",
        action="store_true",
        help="Run product tests only"
    )
    
    parser.add_argument(
        "--regression",
        action="store_true",
        help="Run full regression suite"
    )
    
    parser.add_argument(
        "--bdd",
        action="store_true",
        help="Run BDD feature tests"
    )
    
    parser.add_argument(
        "--parallel",
        type=int,
        default=1,
        help="Number of parallel workers (default: 1)"
    )
    
    parser.add_argument(
        "--report",
        action="store_true",
        help="Generate HTML report"
    )
    
    parser.add_argument(
        "--validate",
        action="store_true",
        help="Validate test setup"
    )
    
    args = parser.parse_args()
    
    if args.validate:
        print("\nValidating test setup...")
        result = run_command(
            "python validate_setup.py",
            "Setup Validation"
        )
        sys.exit(result)
    
    pytest_command = "pytest -v"
    
    if args.smoke:
        pytest_command += " -m smoke"
        description = "Smoke Tests"
    elif args.login:
        pytest_command += " tests/test_login.py"
        description = "Login Tests"
    elif args.product:
        pytest_command += " tests/test_product.py"
        description = "Product Tests"
    elif args.regression:
        pytest_command += " -m regression"
        description = "Regression Tests"
    elif args.bdd:
        pytest_command += " features/"
        description = "BDD Feature Tests"
    else:
        description = "All Tests"
    
    if args.parallel > 1:
        pytest_command += f" -n {args.parallel}"
        description += f" (Parallel: {args.parallel} workers)"
    
    if args.report:
        pytest_command += " --html=test-report.html --self-contained-html"
        description += " with HTML Report"
    
    print("\n" + "="*60)
    print("MiniStore Test Automation - Quick Run")
    print("="*60)
    
    result = run_command(pytest_command, description)
    
    if result == 0:
        print("\n" + "="*60)
        print("✓ Tests Completed Successfully!")
        print("="*60)
    else:
        print("\n" + "="*60)
        print("✗ Tests Failed or Encountered Errors")
        print("="*60)
    
    if args.report:
        print("\nHTML Report generated: test-report.html")
    
    sys.exit(result)


if __name__ == "__main__":
    main()
