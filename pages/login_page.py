"""
Page Object Model for Login page.

This module implements the Page Object Model pattern for the login screen,
providing methods for interacting with login elements and validating behavior.
"""

from appium.webdriver.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from locators.login_locator import LoginLocator
from utils.config import AppiumConfig


class LoginPage:
    """Page Object for Login screen interactions and validations."""
    
    def __init__(self, driver: WebDriver):
        """
        Initialize LoginPage with driver instance.
        
        Args:
            driver: Appium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, AppiumConfig.EXPLICIT_WAIT_TIMEOUT)
    
    def wait_for_login_screen(self) -> bool:
        """
        Wait for login screen to be fully loaded.
        
        Returns:
            bool: True if login screen is displayed, False otherwise
        """
        try:
            self.wait.until(
                EC.presence_of_element_located(LoginLocator.USERNAME_INPUT)
            )
            return True
        except TimeoutException:
            return False
    
    def enter_username(self, username: str) -> None:
        """
        Enter username into username input field.
        
        Args:
            username: Username text to enter
            
        Raises:
            NoSuchElementException: If username field is not found
        """
        try:
            username_field = self.wait.until(
                EC.presence_of_element_located(LoginLocator.USERNAME_INPUT)
            )
            username_field.clear()
            username_field.send_keys(username)
        except TimeoutException as error:
            raise NoSuchElementException(
                "Username field not found on login screen"
            ) from error
    
    def enter_password(self, password: str) -> None:
        """
        Enter password into password input field.
        
        Args:
            password: Password text to enter
            
        Raises:
            NoSuchElementException: If password field is not found
        """
        try:
            password_field = self.wait.until(
                EC.presence_of_element_located(LoginLocator.PASSWORD_INPUT)
            )
            password_field.clear()
            password_field.send_keys(password)
        except TimeoutException as error:
            raise NoSuchElementException(
                "Password field not found on login screen"
            ) from error
    
    def click_login_button(self) -> None:
        """
        Click the login button to submit credentials.
        
        Raises:
            NoSuchElementException: If login button is not found
        """
        try:
            login_button = self.wait.until(
                EC.element_to_be_clickable(LoginLocator.LOGIN_BUTTON)
            )
            login_button.click()
        except TimeoutException as error:
            raise NoSuchElementException(
                "Login button not found or not clickable"
            ) from error
    
    def perform_login(self, username: str, password: str) -> None:
        """
        Execute complete login flow with provided credentials.
        
        Args:
            username: Username for login
            password: Password for login
        """
        self.wait_for_login_screen()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
    
    def is_error_message_displayed(self) -> bool:
        """
        Check if error message is displayed after login attempt.
        
        Returns:
            bool: True if error message is visible, False otherwise
        """
        try:
            error_element = self.driver.find_element(
                *LoginLocator.ERROR_MESSAGE
            )
            return error_element.is_displayed()
        except NoSuchElementException:
            return False
    
    def get_error_message_text(self) -> str:
        """
        Retrieve error message text from login screen.
        
        Returns:
            str: Error message text, or empty string if not found
        """
        try:
            error_element = self.wait.until(
                EC.presence_of_element_located(LoginLocator.ERROR_MESSAGE)
            )
            return error_element.text
        except TimeoutException:
            return ""
    
    def is_login_button_enabled(self) -> bool:
        """
        Check if login button is in enabled state.
        
        Returns:
            bool: True if button is enabled, False otherwise
        """
        try:
            login_button = self.driver.find_element(
                *LoginLocator.LOGIN_BUTTON
            )
            return login_button.is_enabled()
        except NoSuchElementException:
            return False
    
    def clear_username_field(self) -> None:
        """Clear username input field content."""
        username_field = self.driver.find_element(
            *LoginLocator.USERNAME_INPUT
        )
        username_field.clear()
    
    def clear_password_field(self) -> None:
        """Clear password input field content."""
        password_field = self.driver.find_element(
            *LoginLocator.PASSWORD_INPUT
        )
        password_field.clear()
