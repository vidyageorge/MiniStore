# MiniStore - Mobile Test Automation Framework

Enterprise-grade Appium test automation framework for MiniStore mobile application using Python, Pytest, and BDD (Cucumber).

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start Services
```bash
# Terminal 1: Start Appium
appium

# Terminal 2: Start Emulator
emulator -avd Pixel_6_API_33
```

### 3. Run Tests
```bash
# Validate setup
python validate_setup.py

# Run smoke tests
pytest tests/test_login.py -m smoke -v

# Run all tests
pytest tests/ -v

# With HTML report
pytest tests/ --html=report.html --self-contained-html

# Using helper script
python run_tests.py --smoke
python run_tests.py --login --report
```

---

## Project Structure

```
MiniStore/
├── features/              # BDD feature files (Gherkin)
│   ├── mobile_login.feature
│   ├── mobile_product.feature
│   └── step_definitions/  # Step implementations
│
├── tests/                 # Test entry points
│   ├── test_login.py     # Login BDD tests
│   └── test_product.py   # Product BDD tests
│
├── pages/                 # Page Object Model
│   ├── common_constants.py  # All constants in one place
│   ├── login_page.py
│   └── product_page.py
│
├── locators/              # Element locators
│   ├── login_locator.py
│   └── product_locator.py
│
├── utils/                 # Utilities
│   ├── config.py
│   └── driver_factory.py
│
├── conftest.py           # Pytest fixtures
├── pytest.ini            # Pytest configuration
├── requirements.txt      # Dependencies
└── run_tests.py         # Test runner script
```

---

## Test Coverage

### Valid Login (3 tests)
- ✅ Successful login with valid credentials
- ✅ Navigation elements visible
- ✅ Products loaded

### Invalid Login (13 tests)
- ✅ Empty credentials
- ✅ Invalid username/password
- ✅ Special characters
- ✅ SQL injection (security)
- ✅ Case sensitivity
- ✅ Parameterized combinations (5 scenarios)

### Product Tests (4 tests)
- ✅ Product screen display
- ✅ Product list validation
- ✅ UI elements verification

**Total: 20 automated test cases**

---

## Running Tests

### By Marker
```bash
pytest -m smoke              # Smoke tests
pytest -m login              # Login tests
pytest -m product            # Product tests
pytest -m regression         # Regression suite
pytest -m security           # Security tests
```

### By File
```bash
pytest tests/test_login.py -v
pytest tests/test_product.py -v
pytest features/ -v          # BDD tests
```

### Specific Scenario
```bash
pytest tests/test_login.py -k "valid login" -v
pytest tests/test_login.py -k "SQL injection" -v
```

### Parallel Execution
```bash
pytest tests/ -n auto        # Use all CPU cores
pytest tests/ -n 2           # 2 parallel workers
```

### With Reports
```bash
pytest --html=report.html --self-contained-html
pytest --alluredir=allure-results
```

---

## Configuration

### Update Test Credentials
Edit `utils/config.py`:
```python
VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"
```

### Update Device Settings
Edit `utils/config.py`:
```python
ANDROID_PLATFORM_VERSION = "13"
ANDROID_DEVICE_NAME = "emulator-5554"
```

### Update APK Path
Edit `utils/config.py`:
```python
APK_PATH = "path/to/your/app.apk"
```

---

## BDD Features

### Writing Scenarios
Create feature files in `features/`:
```gherkin
Feature: Login
  Scenario: Valid login
    Given the mobile application is launched
    When I enter username "user"
    And I enter password "pass"
    Then I should see the products screen
```

### Implementing Steps
Add step definitions in `features/step_definitions/`:
```python
@given("the mobile application is launched")
def app_launched(driver):
    assert driver is not None
```

---

## Helper Scripts

### validate_setup.py
Validates environment configuration:
```bash
python validate_setup.py
```

### run_tests.py
Quick test execution:
```bash
python run_tests.py --smoke           # Smoke tests
python run_tests.py --login           # Login tests
python run_tests.py --regression      # Full regression
python run_tests.py --smoke --report  # With HTML report
python run_tests.py --parallel 2      # Parallel execution
```

---

## Prerequisites

### Required Software
- Python 3.8+
- Node.js & npm
- Appium Server
- Android SDK & Studio
- Java JDK 8+
- Android Emulator or Device

### Installation
```bash
# Install Appium
npm install -g appium
appium driver install uiautomator2

# Verify installation
python --version
appium -v
adb devices
```

### Environment Variables
```bash
# Windows
setx ANDROID_HOME "C:\Users\<user>\AppData\Local\Android\Sdk"
setx JAVA_HOME "C:\Program Files\Java\jdk-11"
```

---

## Troubleshooting

### Device Not Detected
```bash
adb kill-server
adb start-server
adb devices
```

### Appium Connection Failed
```bash
# Check Appium status
curl http://localhost:4723/status

# Kill and restart
taskkill /F /IM node.exe
appium
```

### Tests Failing
1. Verify Appium is running
2. Check device is connected
3. Validate APK path is correct
4. Review screenshots in `screenshots/` folder

---

## Test Markers

| Marker | Description | Usage |
|--------|-------------|-------|
| `smoke` | Critical tests | `pytest -m smoke` |
| `login` | Login tests | `pytest -m login` |
| `product` | Product tests | `pytest -m product` |
| `regression` | Full suite | `pytest -m regression` |
| `security` | Security tests | `pytest -m security` |

### Combining Markers
```bash
pytest -m "smoke and login"           # AND
pytest -m "smoke or login"            # OR
pytest -m "regression and not security"  # NOT
```

---

## Framework Features

✅ **Page Object Model** - Clean, maintainable architecture  
✅ **BDD Support** - Gherkin scenarios with pytest-bdd  
✅ **Data-Driven** - Parameterized tests  
✅ **Multiple Reports** - HTML, Allure, JUnit  
✅ **Auto Screenshots** - Captured on failures  
✅ **Parallel Execution** - Faster test runs  
✅ **CI/CD Ready** - GitHub Actions compatible  

---

## Adding New Tests

### 1. Create Feature File
```gherkin
# features/new_feature.feature
Feature: New Feature
  Scenario: Test scenario
    Given precondition
    When action
    Then result
```

### 2. Implement Steps
```python
# features/step_definitions/test_new_steps.py
@given("precondition")
def precondition(driver):
    # implementation
```

### 3. Create Test File
```python
# tests/test_new.py
from pytest_bdd import scenarios
scenarios('../features/new_feature.feature')
```

---

## License

This project is for educational and testing purposes.

---

## Support

For issues:
1. Check Appium server logs
2. Review screenshots in `screenshots/`
3. Verify device connectivity with `adb devices`
4. Run `python validate_setup.py`

---

**Status:** Production Ready ✅  
**Framework Version:** 1.0.0  
**Test Cases:** 20 automated tests
