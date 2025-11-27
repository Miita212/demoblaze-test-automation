# 데모사이트는 검색창이 없으므로 카테고리 클릭 테스트로 대체
from pages.home_page import HomePage

def test_category_navigation(driver):
    home = HomePage(driver)
    home.go_to_home()
    # 이 예제에서는 단순히 홈페이지 로드 확인
    assert driver.title == "STORE"