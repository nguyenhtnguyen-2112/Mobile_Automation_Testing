import logging
import os
import time
from datetime import datetime

from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from utils.constants import DEFAULT_TIMEOUT, MAX_SWIPES, SWIPE_DURATION

logger = logging.getLogger(__name__)


class BasePage:
    def __init__(self, driver, platform: str):
        self.driver = driver
        self.platform = platform.lower()

        if self.platform not in ("android", "ios"):
            raise ValueError(
                f"Unsupported platform: '{self.platform}'. Must be 'android' or 'ios'."
            )

        self.driver.implicitly_wait(DEFAULT_TIMEOUT)

    # ---- Locators ----
    def tooltip_button(self):
        if self.platform == "android":
            return AppiumBy.ID, "com.traveloka.android:id/button_tooltip"
        return AppiumBy.ACCESSIBILITY_ID, "Tooltip"

    # ---- Element Helpers ----
    def find(self, locator, timeout: int = DEFAULT_TIMEOUT):
        return self.wait_visible(locator, timeout)

    def find_and_click(self, locator, timeout: int = DEFAULT_TIMEOUT, retries: int = 3):
        """Find element and click with retry for stale elements."""
        for attempt in range(retries):
            try:
                element = self.wait_visible(locator, timeout)
                element.click()
                return
            except StaleElementReferenceException:
                logger.warning(f"Stale element, retrying click ({attempt + 1}/{retries})")
                time.sleep(1)

        # Final attempt if all retries fail
        element = self.wait_visible(locator, timeout)
        element.click()

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator, timeout: int = DEFAULT_TIMEOUT):
        self.find(locator, timeout).click()

    def type_text(self, locator, text: str, timeout: int = DEFAULT_TIMEOUT):
        field = self.find(locator, timeout)
        field.clear()
        field.send_keys(text)

    def is_visible(self, locator, timeout: int = DEFAULT_TIMEOUT) -> bool:
        try:
            self.wait_visible(locator, timeout)
            return True
        except Exception:
            return False

    def wait_visible(self, locator, timeout: int = DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    # ---- Common Actions ----
    def scroll_to_element(self, locator, max_swipes: int = MAX_SWIPES):
        """Scroll until element is visible or max swipes reached."""
        for _ in range(max_swipes):
            try:
                element = self.driver.find_element(*locator)
                if element.is_displayed():
                    return element
            except (NoSuchElementException, StaleElementReferenceException):
                pass

            size = self.driver.get_window_size()
            start_x = size["width"] // 2
            start_y = int(size["height"] * 0.7)
            end_y = int(size["height"] * 0.3)

            self.driver.swipe(start_x, start_y, start_x, end_y, SWIPE_DURATION)

        # Final attempt after swiping
        return self.driver.find_element(*locator)

    def dismiss_popup(self, locator, timeout: int = DEFAULT_TIMEOUT):
        """Dismiss popup if visible, otherwise ignore silently."""
        try:
            btn = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            btn.click()
            logger.info("Popup dismissed successfully")
        except Exception:
            logger.debug("No popup to dismiss")

    def dismiss_tooltips(self, max_attempts: int = 10, timeout: int = DEFAULT_TIMEOUT):
        """Dismiss tooltips up to max_attempts times."""
        for attempt in range(max_attempts):
            try:
                btn = WebDriverWait(self.driver, timeout).until(
                    EC.visibility_of_element_located(self.tooltip_button())
                )
                btn.click()
                logger.info(f"Tooltip dismissed ({attempt + 1})")
            except Exception:
                logger.debug("No more tooltips found")
                break

    def take_screenshot(self, name: str = "screenshot") -> str:
        """Take screenshot and save with timestamp."""
        screenshot_dir = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots"
        )
        os.makedirs(screenshot_dir, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(screenshot_dir, f"{name}_{timestamp}.png")

        self.driver.save_screenshot(filepath)
        logger.info(f"Screenshot saved at: {filepath}")
        return filepath
