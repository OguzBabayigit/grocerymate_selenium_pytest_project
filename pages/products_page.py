from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class ProductsPage(BasePage):
    """Page Object for products and search functionality"""

    # LOCATOR'LAR:
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Search Products']")
    PRODUCT_CARDS = (By.CLASS_NAME, "product-card")
    PRODUCT_NAMES = (By.CLASS_NAME, "lead")
    ADD_TO_CART_BUTTONS = (By.CLASS_NAME, "btn-cart")

    def __init__(self, driver):
        super().__init__(driver)

    def search_product(self, search_term):
        """Search for a product"""
        self.type(self.SEARCH_INPUT, search_term)

    def get_product_names_simple(self):
        """Basit versiyon - direkt Selenium kullan"""
        try:
            # Direkt Selenium kullanarak elementleri bul
            product_elements = WebDriverWait(self.driver, 10).until(
                EC.presence_of_all_elements_located(self.PRODUCT_NAMES)
            )
            names = [product.text.strip() for product in product_elements if product.text.strip()]
            print(f"Product names found: {names}")
            return names
        except Exception as e:
            print(f"Error getting product names: {e}")
            return []

    def is_product_visible_simple(self, product_name):
        """Basit versiyon - ürün görünür mü kontrol et"""
        product_names = self.get_product_names_simple()
        return any(product_name.lower() in name.lower() for name in product_names)

    def add_first_product_to_cart(self):
        """Add first visible product to cart"""
        try:
            # Find all add to cart buttons
            add_buttons = WebDriverWait(self.driver, 10).until(
                EC.presence_of_all_elements_located(self.ADD_TO_CART_BUTTONS)
            )
            if add_buttons:
                add_buttons[0].click()
                print("✅ Clicked add to cart button")
                return True
            print("❌ No add to cart buttons found")
            return False
        except Exception as e:
            print(f"❌ Error clicking add to cart: {e}")
            return False