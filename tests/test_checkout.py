from pages.home_page import HomePage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import time

def test_checkout_process(driver):
    home = HomePage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)
    
    # 상품 담기
    home.go_to_home()
    home.select_product()
    home.add_product_to_cart()
    home.get_alert_text_and_accept()
    
    # 장바구니 이동
    home.click_cart()
    
    # 주문
    cart.click_place_order()
    checkout.fill_payment_info("Test User", "1234-5678")
    checkout.click_purchase()
    
    assert checkout.is_purchase_success()