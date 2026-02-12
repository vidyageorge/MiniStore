"""
Page Object Model for Product page.

This module implements the Page Object Model pattern for the product catalog screen,
providing methods for interacting with product elements and validating behavior.
"""

from appium.webdriver.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from locators.product_locator import ProductLocator
from utils.config import AppiumConfig


class ProductPage:
    """Page Object for Product screen interactions and validations."""
    
    def __init__(self, driver: WebDriver):
        """
        Initialize ProductPage with driver instance.
        
        Args:
            driver: Appium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, AppiumConfig.EXPLICIT_WAIT_TIMEOUT)
    
    def is_products_screen_displayed(self) -> bool:
        """
        Verify that products screen is displayed after successful login.
        
        Returns:
            bool: True if products screen is visible, False otherwise
        """
        try:
            self.wait.until(
                EC.presence_of_element_located(ProductLocator.WELCOME_TEXT)
            )
            return True
        except TimeoutException:
            return False
    
    def get_products_title_text(self) -> str:
        """
        Retrieve products screen welcome text.
        
        Returns:
            str: Welcome text from products screen
        """
        try:
            title_element = self.wait.until(
                EC.presence_of_element_located(ProductLocator.WELCOME_TEXT)
            )
            return title_element.text
        except TimeoutException:
            return ""
    
    def is_hamburger_menu_displayed(self) -> bool:
        """
        Check if hamburger menu button is visible on screen.
        
        Returns:
            bool: True if menu button is displayed, False otherwise
        """
        try:
            menu_button = self.driver.find_element(
                *ProductLocator.HAMBURGER_MENU_BUTTON
            )
            return menu_button.is_displayed()
        except NoSuchElementException:
            return False
    
    def is_cart_button_displayed(self) -> bool:
        """
        Check if cart button is visible on screen.
        
        Returns:
            bool: True if cart button is displayed, False otherwise
        """
        try:
            cart_button = self.driver.find_element(
                *ProductLocator.CART_BUTTON
            )
            return cart_button.is_displayed()
        except NoSuchElementException:
            return False
    
    def get_product_count(self) -> int:
        """
        Count total number of products displayed on screen.
        
        Returns:
            int: Number of product items found
        """
        try:
            products = self.driver.find_elements(*ProductLocator.PRODUCT_ITEM)
            return len(products)
        except NoSuchElementException:
            return 0
    
    def click_first_product(self) -> None:
        """
        Click on the first product in the catalog.
        
        Raises:
            NoSuchElementException: If no products are found
        """
        try:
            first_product = self.wait.until(
                EC.element_to_be_clickable(ProductLocator.PRODUCT_ITEM)
            )
            first_product.click()
        except TimeoutException as error:
            raise NoSuchElementException(
                "No products found on screen"
            ) from error
    
    def click_add_to_cart_button(self) -> None:
        """
        Click add to cart button for a product.
        
        Raises:
            NoSuchElementException: If add to cart button is not found
        """
        try:
            add_button = self.wait.until(
                EC.element_to_be_clickable(ProductLocator.ADD_TO_CART_BUTTON)
            )
            add_button.click()
        except TimeoutException as error:
            raise NoSuchElementException(
                "Add to cart button not found"
            ) from error
    
    def get_cart_badge_count(self) -> str:
        """
        Get cart badge count showing number of items in cart.
        
        Returns:
            str: Badge count text, or "0" if badge not found
        """
        try:
            badge = self.driver.find_element(*ProductLocator.CART_BADGE)
            return badge.text
        except NoSuchElementException:
            return "0"
