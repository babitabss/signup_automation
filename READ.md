# Signup Automation 

This project automates the signup and login process on:
https://authorized-partner.vercel.app/
I built this using Python and Selenium as part of the QA Intern task.

# What this does

- Opens Chrome automatically
- Goes to the registration page
- Fills all the signup forms step by  step
- Reads the OTP from Mailinator email
- Completes all 4 steps of registration
- Then logs in with the registered account
- Takes screenshots at every step

# Requirements

You need these installed before running:
- Python 3.10 or above
- Google Chrome browser
- Git

# Tools and versions used

- Python 3.13
- Selenium 4.45.0
- pytest 9.1.1
- pytest-html 4.2.0
- Faker 40.23.0
- Google Chrome with auto chromedriver management
- Mailinator for receiving OTP emails


# How to set up and run
- Clone the project
   -git clone https://github.com...
   -cd signup-automation
- Create virtual environment
   -python -m venv myenv
   -myenv/Scripts/activate (for windows)
- Install libraries
   -pip install -r requirements.txt 


# Run tests

- Run everything:
  -pytest -v

- Signup only:
  -pytest tests/test_01_signup.py -v

- Login only:
  -pytest tests/test_02_login.py -v

- View report after running:
  -reports/test_report.html

# Watch browser live
- set HEADLESS=false
- pytest -v

# Test data
- A unique email and phone number is generated every run so
duplicate account errors never happen.
      Email    : qatest@mailinator.com
      Password : Test@1234!

- Login test automatically uses credentials from signup test.
- No manual update needed.

# Notes
- Internet connection required
- OTP arrives within 5 to 10 seconds
- Do not close browser while test is running
- ChromeDriver installs automatically


# Project structure

    utils/driver_factory.py    Chrome browser setup
    utils/signup_page.py       signup page actions
    utils/login_page.py        login page actions
    utils/test_data.py         fake data generator
    tests/test_01_signup.py    signup test
    tests/test_02_login.py     login test
    reports/test_report.html   test report
    conftest.py                shared fixtures


