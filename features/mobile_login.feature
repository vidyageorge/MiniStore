Feature: Mobile Application Login
  As a mobile user
  I want to login to the MiniStore application
  So that I can access the product catalog

  Background:
    Given the mobile application is launched
    And the login screen is displayed

  @smoke @login 
  Scenario: Successful login with valid credentials
    When I enter username "vgvidyageorge@gmail.com"
    And I enter password "Vidya123"
    And I click the login button
    Then I should see the products screen

  @smoke @login
  Scenario: Navigation elements visible after successful login
    When I enter username "vgvidyageorge@gmail.com"
    And I enter password "Vidya123"
    And I click the login button
    Then I should see the products screen
    And the hamburger menu should be visible
    And the cart button should be visible

  @smoke @login
  Scenario: Products loaded after successful login
    When I enter username "standard_user"
    And I enter password "secret_sauce"
    And I click the login button
    Then I should see the products screen
    And the product catalog should contain items

  @regression @login
  Scenario: Login fails with empty username and password
    When I click the login button
    Then I should see an error message
    And I should remain on the login screen
    And I should not be able to access the products screen

  @regression @login
  Scenario: Login fails with valid username and invalid password
    When I enter username "standard_user"
    And I enter password "wrong_password_123"
    And I click the login button
    Then I should see an error message
    And I should not be able to access the products screen

  @regression @login
  Scenario: Login fails with invalid username and valid password
    When I enter username "invalid_user_name"
    And I enter password "secret_sauce"
    And I click the login button
    Then I should see an error message
    And I should not be able to access the products screen

  @regression @login
  Scenario: Login fails with special characters in username
    When I enter username "user@#$%^&*()"
    And I enter password "secret_sauce"
    And I click the login button
    Then I should see an error message

  @security @login
  Scenario: SQL injection attempt is blocked
    When I enter username "' OR '1'='1"
    And I enter password "' OR '1'='1"
    And I click the login button
    Then I should see an error message
    And I should not be able to access the products screen

  @regression @login
  Scenario: Password field is case sensitive
    When I enter username "standard_user"
    And I enter password "SECRET_SAUCE"
    And I click the login button
    Then I should not be able to access the products screen

  @regression @login
  Scenario Outline: Login with various invalid credential combinations
    When I enter username "<username>"
    And I enter password "<password>"
    And I click the login button
    Then I should see an error message
    And I should remain on the login screen

    Examples:
      | username        | password        |
      | invalid_user    | wrong_password  |
      |                 |                 |
      | test@test.com   | 123456          |
      | admin           |                 |
      |                 | password123     |

