from faker import Faker
import random
import string
import time

fake = Faker()


def generate_signup_data():
    unique_tag = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))

    timestamp = str(int(time.time()))[-6:]
    random_end = "".join(random.choices(string.digits, k=2))
    phone = "98-" + timestamp + random_end

    return {
        "first_name":       fake.first_name(),
        "last_name":        fake.last_name(),
        "email":            f"qatest_{unique_tag}@mailinator.com",
        "phone":            phone,
        "password":         "Test@1234!",
        "confirm_password": "Test@1234!",
        "agency_name":      fake.company(),
        "role_in_agency":   "Manager",
        "agency_email":     f"agency_{unique_tag}@mailinator.com",
        "agency_website":   "www.testagency.com",
        "agency_address":   fake.address().replace("\n", ", "),
        "years_of_experience":              "1 year",
        "number_of_students":               "50",
        "focus_area":                       "Undergraduate admissions to Canada",
        "success_metrics":                  "90",
        "business_registration_number":     "REG-" + unique_tag.upper(),
        "certification_details":            "ICEF Certified Education Agent",
    }