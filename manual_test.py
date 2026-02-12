"""Quick manual test to debug login flow."""
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options
import time

# Capabilities
options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "emulator-5554"
options.udid = "emulator-5554"
options.app_package = "com.example.ministoreapp"
options.app_activity = "com.example.ministoreapp.MainActivity"
options.no_reset = False
options.new_command_timeout = 300
options.set_capability("appium:settings[waitForIdleTimeout]", 0)
options.set_capability("appium:settings[waitForSelectorTimeout]", 0)

# Connect to Appium
driver = webdriver.Remote("http://localhost:4723", options=options)
driver.implicitly_wait(10)

print("✅ App launched!")
time.sleep(3)

# Find and fill username
username = driver.find_element(AppiumBy.XPATH, "//android.widget.EditText[1]")
username.click()
time.sleep(1)
username.send_keys("test@example.com")
print("✅ Entered username")
time.sleep(2)

# Find and fill password
password = driver.find_element(AppiumBy.XPATH, "//android.widget.EditText[@password='true']")
password.click()
time.sleep(1)
password.send_keys("password123")
print("✅ Entered password")
time.sleep(2)

# Check if button is enabled
button = driver.find_element(AppiumBy.XPATH, "//android.widget.Button")
print(f"Button enabled: {button.get_attribute('enabled')}")
print(f"Button clickable: {button.get_attribute('clickable')}")

# Try to click anyway
try:
    button.click()
    print("✅ Clicked login button")
    time.sleep(5)
    
    # Check what screen we're on
    page_source = driver.page_source
    if "Welcome Back" in page_source:
        print("❌ Still on login screen")
    else:
        print("✅ Navigated away from login!")
        print("Current screen elements:")
        elements = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")
        for elem in elements[:10]:
            text = elem.text
            if text:
                print(f"  - {text}")
except Exception as e:
    print(f"❌ Error: {e}")

time.sleep(3)
driver.quit()
print("✅ Test complete!")
