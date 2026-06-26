import os
import json
import pytest
from utils.driver_factory import get_driver
from utils.test_data import generate_signup_data

os.makedirs("reports", exist_ok=True)

# Create dummy file for upload
dummy_file_path = os.path.abspath("reports/dummy_document.png")
if not os.path.exists(dummy_file_path):
    with open(dummy_file_path, "wb") as f:
        f.write(
            b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01'
            b'\x00\x00\x00\x01\x08\x02\x00\x00\x00\x90wS\xde\x00\x00'
            b'\x00\x0cIDATx\x9cc\xf8\x0f\x00\x00\x01\x01\x00\x05\x18'
            b'\xd8N\x00\x00\x00\x00IEND\xaeB`\x82'
        )


@pytest.fixture()
def driver():
    headless = os.environ.get("HEADLESS", "false").lower() != "false"
    browser = get_driver(headless=headless)
    yield browser
    browser.quit()


@pytest.fixture()
def signup_data():
    return generate_signup_data()


def save_credentials(email, password):
    """Save credentials to file so login test can use them."""
    data = {
        "email":    email,
        "password": password
    }
    with open("reports/last_credentials.json", "w") as f:
        json.dump(data, f)
    print(f"\n Credentials saved to reports/last_credentials.json")


def load_credentials():
    """Load credentials saved by signup test."""
    path = "reports/last_credentials.json"
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return None