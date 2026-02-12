Feature: Product Catalog
  As a logged in user
  I want to browse the product catalog
  So that I can view and select items to purchase

  Background:
    Given the mobile application is launched
    And I am logged in with valid credentials

  @smoke @product
  Scenario: Product catalog is displayed after login
    Then I should see the products screen
    And the product catalog should not be empty

  @regression @product
  Scenario: Navigation elements are visible
    When I am on the products screen
    Then I should see the hamburger menu button
    And I should see the cart button

  @regression @product
  Scenario: Product list contains items
    When I am on the products screen
    Then I should see at least 1 product
    And each product should have a title
    And each product should have a price
