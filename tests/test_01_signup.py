from utils.signup_page import SignupPage
from conftest import save_credentials


def test_signup_flow(driver, signup_data):
    page = SignupPage(driver)

    # Step 1  Open register page
    page.open_register_page()
    print("\n Register page opened")

    # Step 2  Accept terms
    page.accept_terms_and_continue()
    print(" Terms accepted and Continue clicked")

    # Step 3  Fill account details
    page.fill_agency_details(signup_data)
    print(" Account details filled")
    print(f"   Name  : {signup_data['first_name']} {signup_data['last_name']}")
    print(f"   Email : {signup_data['email']}")
    print(f"   Phone : {signup_data['phone']}")

    # Step 4  Get verification code from Mailinator
    code = page.get_verification_code_from_mailinator(signup_data["email"])
    print(f" Verification code: {code}")

    # Step 5  Enter verification code
    page.enter_verification_code(code)
    print("Verification code entered")

    # Step 6  Fill agency details
    page.fill_step2_agency_details(signup_data)
    print(" Agency details filled")

    # Step 7  Fill professional experience
    page.fill_step3_professional_experience(signup_data)
    print(" Professional experience filled")

    # Step 8  Fill verification and preferences
    page.fill_step4_verification_preferences(signup_data)
    print(" Verification and preferences filled")

    # Step 9  Check signup success
    success = page.is_signup_successful()
    assert success, "Signup failed — check reports/final_result.png"
    print(" Signup completed successfully!")

    # Step 10  Save credentials for login test
    save_credentials(signup_data["email"], signup_data["password"])