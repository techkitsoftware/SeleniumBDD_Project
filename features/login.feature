Feature: Login Functionality

  Scenario: Valid Login
    Given I open the login page
    When I enter valid username and password
    And I click login
    Then I should see the success message
