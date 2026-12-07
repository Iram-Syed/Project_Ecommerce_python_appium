from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage

class ProductsPage(BasePage):
    PRODUCTS_PAGE = (AppiumBy.XPATH, "//*[@text='Products']")

    PRODUCT_IMAGE = (
    AppiumBy.XPATH,
    '//androidx.recyclerview.widget.RecyclerView[@content-desc="Displays all products of catalog"]/android.view.ViewGroup[1]/android.widget.ImageView[@content-desc="Product Image"]'
)
    
    def is_products_page_displayed(self):
        return self.find_element(self.PRODUCTS_PAGE).is_displayed()

    def select_first_product(self):
        self.click(self.PRODUCT_IMAGE)

    
    

