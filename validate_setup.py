"""
Sample script to demonstrate framework usage and validate setup.

This script performs a basic setup validation and demonstrates
how to use the framework components.
"""

import sys
from pathlib import Path
from utils.config import AppiumConfig


def validate_environment():
    """Validate that environment is properly configured."""
    print("=" * 60)
    print("MiniStore Test Framework - Environment Validation")
    print("=" * 60)
    
    print("\n1. Checking APK file...")
    apk_path = Path(AppiumConfig.APK_PATH)
    if apk_path.exists():
        print(f"   ✓ APK found: {apk_path}")
        print(f"   ✓ APK size: {apk_path.stat().st_size / (1024*1024):.2f} MB")
    else:
        print(f"   ✗ APK not found: {apk_path}")
        print("   → Please ensure app-debug.apk is in the project root")
        return False
    
    print("\n2. Checking screenshot directory...")
    screenshot_dir = Path(AppiumConfig.SCREENSHOT_DIR)
    try:
        screenshot_dir.mkdir(exist_ok=True)
        print(f"   ✓ Screenshot directory ready: {screenshot_dir}")
    except Exception as error:
        print(f"   ✗ Failed to create screenshot directory: {error}")
        return False
    
    print("\n3. Configuration Summary:")
    print(f"   • Appium Server: {AppiumConfig.APPIUM_SERVER_URL}")
    print(f"   • Platform: {AppiumConfig.ANDROID_PLATFORM_NAME}")
    print(f"   • Platform Version: {AppiumConfig.ANDROID_PLATFORM_VERSION}")
    print(f"   • Device Name: {AppiumConfig.ANDROID_DEVICE_NAME}")
    print(f"   • Implicit Wait: {AppiumConfig.IMPLICIT_WAIT_TIMEOUT}s")
    print(f"   • Explicit Wait: {AppiumConfig.EXPLICIT_WAIT_TIMEOUT}s")
    
    print("\n4. Test Credentials:")
    print(f"   • Valid Username: {AppiumConfig.VALID_USERNAME}")
    print(f"   • Valid Password: {AppiumConfig.VALID_PASSWORD}")
    
    print("\n" + "=" * 60)
    print("Environment validation completed successfully!")
    print("=" * 60)
    
    print("\nNext Steps:")
    print("1. Start Appium server: appium")
    print("2. Start Android emulator or connect device")
    print("3. Run tests: pytest -v")
    print("4. Run smoke tests: pytest -m smoke")
    
    return True


def display_project_structure():
    """Display project structure overview."""
    print("\n" + "=" * 60)
    print("Project Structure Overview")
    print("=" * 60)
    
    structure = """
MiniStore/
├── features/                  # BDD feature files
│   ├── mobile_login.feature
│   ├── mobile_product.feature
│   └── step_definitions/
│
├── tests/                     # Pytest test cases
│   ├── test_login.py         # Valid & Invalid login tests
│   └── test_product.py       # Product catalog tests
│
├── pages/                     # Page Object Model
│   ├── login_page.py
│   └── product_page.py
│
├── locators/                  # Element locators
│   ├── login_locator.py
│   └── product_locator.py
│
├── utils/                     # Utilities
│   ├── driver_factory.py
│   └── config.py
│
├── conftest.py               # Pytest fixtures
├── pytest.ini                # Pytest config
└── requirements.txt          # Dependencies
    """
    print(structure)


def main():
    """Main execution function."""
    try:
        print("\n")
        display_project_structure()
        
        if not validate_environment():
            sys.exit(1)
        
        print("\n✓ Setup validation completed successfully!")
        print("\nFramework is ready to use.")
        
    except Exception as error:
        print(f"\n✗ Setup validation failed: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
