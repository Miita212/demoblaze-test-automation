import random
import string
from pages.home_page import HomePage
from pages.signup_page import SignupPage

def test_signup_success(driver):
    home = HomePage(driver)
    signup = SignupPage(driver)
    
    # 랜덤 유저 생성
    random_user = "test_" + ''.join(random.choices(string.ascii_lowercase, k=8))
    
    home.go_to_home()
    home.click_signup()
    signup.sign_up(random_user, "password123")
    
    alert_text = signup.get_alert_text_and_accept()
    assert alert_text == "Sign up successful."