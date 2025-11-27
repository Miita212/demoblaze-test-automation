from pages.home_page import HomePage
from pages.cart_page import CartPage

def test_add_to_cart(driver):
    home = HomePage(driver)
    cart = CartPage(driver)
    
    home.go_to_home()
    home.select_product() # S6 선택
    home.add_product_to_cart()
    
    alert_text = home.get_alert_text_and_accept()
    assert alert_text == "Product added"
    
    home.click_cart()
    assert "Samsung galaxy s6" in cart.get_first_product_name()