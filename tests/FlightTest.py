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
from pages.FlightPage import FlightPage

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE_DIR, "data", "accounts.json"), encoding="utf-8") as f:
    accounts = json.load(f)


class FlightTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.platform = os.environ.get("PLATFORM")
        if cls.platform not in ("android", "ios"):
            raise ValueError("PLATFORM environment variable must be set to 'android' or 'ios'")

        cls.driver = create_driver(cls.platform)

        logger.info("Logging in before flight tests...")
        try:
            login_page = LoginPage(cls.driver, cls.platform)
            user = accounts["valid_user_2"]
            login_page.go_to_login()
            login_page.input_email_or_phone(user["phone"])
            login_page.input_password(decode(user["password"]))
            login_page.click_sign_in_button()
            logger.info("Login successful")
        except Exception as e:
            cls.driver.quit()
            raise RuntimeError(f"Login setup failed: {e}")

    def setUp(self):
        logger.info(f"Activating app for platform: {self.platform}")
        if self.platform == "android":
            self.driver.activate_app(ANDROID_PACKAGE)
        else:
            self.driver.activate_app(IOS_BUNDLE_ID)

    def tearDown(self):
        if sys.exc_info()[0] is not None:
            self._save_screenshot()
        logger.info(f"Terminating app for platform: {self.platform}")
        if self.platform == "android":
            self.driver.terminate_app(ANDROID_PACKAGE)
        else:
            self.driver.terminate_app(IOS_BUNDLE_ID)

    def _save_screenshot(self):
        page = FlightPage(self.driver, self.platform)
        page.take_screenshot(self._testMethodName)

    @classmethod
    def tearDownClass(cls):
        logger.info("Closing driver after all tests")
        cls.driver.quit()

    # ---- Helpers ----
    def _search_basic_flight(self, page, from_city, from_code, to_city, to_code):
        page.tap_flights_option()
        page.enter_departure(from_city, from_code)
        page.enter_destination(to_city, to_code)
        page.select_departure_date()
        page.tap_search()

    # ---- Tests ----
    def test_search_flight_and_verify_results(self):
        logger.info("TC: Search flight and verify route results")
        page = FlightPage(self.driver, self.platform)

        page.search_flight("Hồ Chí Minh", "SGN", "Hà Nội", "HAN")
        page.verify_flight_results("SGN", "HAN")

    def test_search_and_filter_flights(self):
        logger.info("TC: Search and filter flights")
        page = FlightPage(self.driver, self.platform)

        self._search_basic_flight(page, "Hồ Chí Minh", "SGN", "Hà Nội", "HAN")

        self.assertTrue(
            page.is_flight_results_displayed(),
            "Flight results should be displayed before applying filters"
        )

        page.apply_filters(airline_name="Vietnam Airlines", stops_label="Bay thẳng")
        page.verify_filtered_results("SGN", "HAN", airline_name="Vietnam Airlines", stops_label="Bay thẳng")


if __name__ == "__main__":
    unittest.main()
