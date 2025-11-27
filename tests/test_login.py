import time
from pages.home_page import HomePage
from pages.signup_page import SignupPage
from pages.login_page import LoginPage
import random
import string

def test_login_success(driver):
    # 로그인 테스트를 위해 가입 먼저 수행
    home = HomePage(driver)
    signup = SignupPage(driver)
    login = LoginPage(driver)

    random_user = "user_" + ''.join(random.choices(string.ascii_lowercase, k=5))
    pwd = "123"

    home.go_to_home()
    home.click_signup()
    signup.sign_up(random_user, pwd)
    signup.get_alert_text_and_accept()

    home.click_login()
    login.login(random_user, pwd)
    
    time.sleep(2) # 로그인 처리 대기
    assert "Welcome" in login.get_welcome_message()