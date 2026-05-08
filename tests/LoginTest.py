import json
import logging
import os
import sys
import unittest

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.DriverFactory import create_driver
from utils.DataUtils import decode
from utils.constants import ANDROID_PACKAGE, IOS_BUNDLE_ID
from pages.LoginPage import LoginPage

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE_DIR, "data", "accounts.json"), encoding="utf-8") as f:
    accounts = json.load(f)


class LoginTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.platform = os.environ.get("PLATFORM")
        if cls.platform not in ("android", "ios"):
            raise ValueError("PLATFORM environment variable must be set to 'android' or 'ios'")
        cls.driver = create_driver(cls.platform)
        logger.info(f"Driver created for platform: {cls.platform}")

    @classmethod
    def tearDownClass(cls):
        logger.info("Closing driver after all login tests")
        cls.driver.quit()

    def setUp(self):
        logger.info(f"Resetting and activating app for platform: {self.platform}")
        try:
            if self.platform == "android":
                self.driver.execute_script("mobile: clearApp", {"appId": ANDROID_PACKAGE})
                self.driver.activate_app(ANDROID_PACKAGE)
            else:
                self.driver.terminate_app(IOS_BUNDLE_ID)
                self.driver.reset()
                self.driver.activate_app(IOS_BUNDLE_ID)
        except Exception as e:
            logger.error(f"App setup failed: {e}")
            raise

    def tearDown(self):
        if sys.exc_info()[0] is not None:
            self._save_screenshot()

    def _save_screenshot(self):
        page = LoginPage(self.driver, self.platform)
        page.take_screenshot(self._testMethodName)

    # ---- Helpers ----
    def _perform_login(self, email: str, password: str = None):
        """Helper to perform login with optional password."""
        page = LoginPage(self.driver, self.platform)
        page.go_to_login()
        page.input_email_or_phone(email)
        if password:
            page.input_password(password)
            page.click_sign_in_button()
        return page

    # ---- Tests ----
    def test_login_invalid_account(self):
        logger.info("TC: Login with invalid account")
        user = accounts["invalid_user"]
        page = self._perform_login(user["email"])
        self.assertTrue(page.is_sign_up_button_displayed(), "Sign up button should be displayed for invalid account")

    def test_login_valid(self):
        logger.info("TC: Login with valid credentials")
        user = accounts["valid_user"]
        page = self._perform_login(user["email"], decode(user["password"]))
        result = page.verify_login_success()
        logger.info(f"Login result: {result}")
        self.assertIn(result, ["verification", "home"], "Login should lead to verification form or home screen")


if __name__ == "__main__":
    unittest.main()
