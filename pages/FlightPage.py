import logging
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import StaleElementReferenceException

from pages.BasePage import BasePage

logger = logging.getLogger(__name__)


class FlightPage(BasePage):
    def __init__(self, driver, platform: str):
        super().__init__(driver, platform)

    # ---- Locators ----
    def flights_tab(self):
        return (
            (AppiumBy.XPATH,
             '//android.widget.TextView[@resource-id="text_view_product_text" and @text="Tìm chuyến bay"]')
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "Flights")
        )

    def from_field(self):
        return (
            (AppiumBy.XPATH, "//android.view.View[@resource-id='flight_searchform_textfield_origin']")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "DepartureField")
        )

    def to_field(self):
        return (
            (AppiumBy.XPATH, "//android.view.View[@resource-id='flight_searchform_textfield_destination']")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "DestinationField")
        )

    def search_airport_field(self):
        return (
            (AppiumBy.XPATH, "//android.widget.EditText[@resource-id='bm_text_field']")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "SearchAirportField")
        )

    def airport_result_item(self):
        return (AppiumBy.XPATH,
                "//android.widget.TextView[@resource-id=\"text_view_airport_code\"]") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "AirportResult")

    def departure_date_field(self):
        return (AppiumBy.XPATH,
                "//android.view.View[@resource-id=\"flight_searchform_add_return_date\"]") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "DepartureDate")

    def calendar_next_month(self):
        return (AppiumBy.ID,
                "com.traveloka.android:id/image_view_next") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "NextMonth")

    def calendar_day(self, day):
        return (AppiumBy.XPATH,
                f'//*[@text="{day}"]') if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, f"Day{day}")

    def calendar_done_button(self):
        return (AppiumBy.ID,
                "com.traveloka.android:id/button_pick") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "Done")

    def search_button(self):
        return (AppiumBy.XPATH,
                "//android.view.View[@resource-id=\"btn_search\"]") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "SearchFlights")

    def flight_result_list(self):
        return (AppiumBy.ID,
                "com.traveloka.android.flight:id/result_container") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "FlightResultList")

    def flight_result_item(self):
        return (AppiumBy.XPATH,
                "//android.widget.FrameLayout[@resource-id=\"com.traveloka.android.flight:id/inventory_parent_layout\"]") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "FlightItem")

    def flight_from_route_text(self):
        return (AppiumBy.XPATH,
                "//android.widget.TextView[@resource-id=\"com.traveloka.android.flight:id/text_departure_airport_code\"]") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "FlightRoute")

    def flight_next_route_text(self):
        return (AppiumBy.XPATH,
                "//android.widget.TextView[@resource-id=\"com.traveloka.android.flight:id/text_arrival_airport_code\"]") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "FlightRoute")

    def airport_result_by_name(self, name):
        return (AppiumBy.XPATH,
                f'//android.widget.TextView[@resource-id="text_view_airport_code" and @text="{name}"]') if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, name)

    def close_popup_button(self):
        return (AppiumBy.ID,
                "com.traveloka.android:id/view_close_button") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "ClosePopup")

    def remove_return_date_button(self):
        return (AppiumBy.XPATH,
                '//android.view.View[@resource-id="flight_searchform_remove_return_date"]') if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "RemoveReturnDate")

    # ---- Filter Locators ----
    def filter_button(self):
        return (AppiumBy.XPATH,
                "//android.widget.TextView[@resource-id=\"flight_result_filter_button_title\"]") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "Filter")

    def filter_airline_section(self):
        return (AppiumBy.ID,
                'com.traveloka.android.flight:id/layer_airline') if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "AirlineFilter")

    def filter_airline_option(self, airline_name):
        return (AppiumBy.XPATH,
                f'//android.widget.TextView[@content-desc="flight_resultfilter_airline_name" and @text="{airline_name}"]') if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, airline_name)

    def filter_stops_section(self):
        return (AppiumBy.ID,
                'com.traveloka.android.flight:id/layer_transit') if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "StopsFilter")

    def filter_stops_option(self, stops_label):
        return (AppiumBy.XPATH,
                f'//android.widget.Button[@text="{stops_label}"]') if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, stops_label)

    def filter_apply_button(self):
        return (AppiumBy.ID,
                "com.traveloka.android.flight:id/dbwShow") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "ApplyFilter")

    def filter_reset_button(self):
        return (AppiumBy.ID,
                "com.traveloka.android.flight:id/tvReset") if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "ResetFilter")

    def flight_airline_name_text(self):
        return (AppiumBy.XPATH,
                '//android.widget.TextView[@content-desc="text_view_flight_name "]') if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "AirlineName")

    def flight_stops_text(self):
        return (AppiumBy.XPATH,
                '//android.widget.TextView[@resource-id="com.traveloka.android.flight:id/text_number_of_transit"]') if self.platform == "android" else (
            AppiumBy.ACCESSIBILITY_ID, "StopsText")

    # ---- Actions ----
    def dismiss_popup(self, locator=None):
        """Dismiss popup if visible, otherwise ignore."""
        locator = locator or self.close_popup_button()
        super().dismiss_popup(locator)

    def tap_flights_option(self):
        logger.info("Tapping Flights option")
        self.dismiss_tooltips()
        self.scroll_to_element(self.flights_tab()).click()

    def enter_departure(self, city: str, code: str):
        logger.info(f"Entering departure: {city} ({code})")
        self.click(self.from_field())
        search_field = self.find(self.search_airport_field())
        search_field.clear()
        search_field.send_keys(city)
        self.find_and_click(self.airport_result_by_name(code))

    def enter_destination(self, city: str, code: str):
        logger.info(f"Entering destination: {city} ({code})")
        self.click(self.to_field())
        search_field = self.find(self.search_airport_field())
        search_field.clear()
        search_field.send_keys(city)
        self.find_and_click(self.airport_result_by_name(code))

    def dismiss_return_date(self):
        if self.is_visible(self.remove_return_date_button()):
            self.click(self.remove_return_date_button())
            logger.info("Return date dismissed")

    def select_departure_date(self):
        logger.info("Selecting departure date")
        self.dismiss_return_date()
        self.click(self.departure_date_field())

    def tap_search(self):
        logger.info("Tapping search button")
        self.click(self.search_button())
        self.dismiss_tooltips()
        self.dismiss_popup()

    def search_flight(self, from_city: str, from_code: str, to_city: str, to_code: str):
        self.tap_flights_option()
        self.enter_departure(from_city, from_code)
        self.enter_destination(to_city, to_code)
        self.select_departure_date()
        self.tap_search()

    # ---- Filter Actions ----
    def open_filter(self):
        logger.info("Opening filter panel")
        self.dismiss_popup()
        self.find(self.filter_button()).click()

    def select_airline_filter(self, airline_name: str):
        logger.info(f"Selecting airline filter: {airline_name}")
        self.find(self.filter_airline_section())
        self.scroll_to_element(self.filter_airline_option(airline_name)).click()

    def select_stops_filter(self, stops_label: str):
        logger.info(f"Selecting stops filter: {stops_label}")
        self.find(self.filter_stops_section())
        self.scroll_to_element(self.filter_stops_option(stops_label)).click()

    def apply_filter(self):
        logger.info("Applying filter")
        self.click(self.filter_apply_button())

    def reset_filter(self):
        logger.info("Resetting filter")
        self.click(self.filter_reset_button())

    def apply_filters(self, airline_name: str = None, stops_label: str = None):
        self.open_filter()
        if airline_name:
            self.select_airline_filter(airline_name)
        if stops_label:
            self.select_stops_filter(stops_label)
        self.apply_filter()

    # ---- Verifications ----
    def is_flight_results_displayed(self) -> bool:
        try:
            self.dismiss_popup()
            self.find(self.flight_result_list())
            items = self.find_all(self.flight_result_item())
            return len(items) > 0
        except Exception:
            return False

    def _verify_routes(self, from_city: str, to_city: str, errors: list):
        """Verify departure and arrival routes in flight results."""
        try:
            from_elements = self.find_all(self.flight_from_route_text())
            to_elements = self.find_all(self.flight_next_route_text())

            if not from_elements:
                errors.append("Departure route text not found")
            if not to_elements:
                errors.append("Arrival route text not found")

            for i, el in enumerate(from_elements):
                try:
                    if from_city.upper()[:3] not in el.text.upper():
                        errors.append(f"Flight #{i+1}: Departure route '{el.text}' does not match '{from_city}'")
                except StaleElementReferenceException:
                    errors.append(f"Flight #{i+1}: Departure route element became stale")

            for i, el in enumerate(to_elements):
                try:
                    if to_city.upper()[:3] not in el.text.upper():
                        errors.append(f"Flight #{i+1}: Arrival route '{el.text}' does not match '{to_city}'")
                except StaleElementReferenceException:
                    errors.append(f"Flight #{i+1}: Arrival route element became stale")
        except Exception as e:
            errors.append(f"Could not verify route text: {e}")

    def verify_flight_results(self, from_city: str, to_city: str):
        errors = []
        try:
            self.find(self.flight_result_list())
        except Exception as e:
            errors.append(f"Flight result list not found: {e}")

        if not self.find_all(self.flight_result_item()):
            errors.append("No flight results found")

        self._verify_routes(from_city, to_city, errors)

        if errors:
            self.take_screenshot("verify_flight_results_fail")
            raise AssertionError("Flight search verification errors:\n" + "\n".join(errors))

        logger.info("Flight results verified successfully")

    def verify_filtered_results(self, from_city: str, to_city: str, airline_name: str = None, stops_label: str = None):
        errors = []
        try:
            self.find(self.flight_result_list())
        except Exception as e:
            errors.append(f"Flight result list not found: {e}")

        if not self.find_all(self.flight_result_item()):
            errors.append("No flight results found after applying filters")

        self._verify_routes(from_city, to_city, errors)

        if airline_name:
            try:
                for i, el in enumerate(self.find_all(self.flight_airline_name_text())):
                    if airline_name.upper() not in el.text.upper():
                        errors.append(f"Flight #{i+1}: Airline '{el.text}' does not match filter '{airline_name}'")
            except Exception as e:
                errors.append(f"Could not verify airline filter: {e}")

        if stops_label:
            try:
                for i, el in enumerate(self.find_all(self.flight_stops_text())):
                    if stops_label.upper() not in el.text.upper():
                        errors.append(f"Flight #{i+1}: Stops '{el.text}' does not match filter '{stops_label}'")
            except Exception as e:
                errors.append(f"Could not verify stops filter: {e}")

        if errors:
            self.take_screenshot("verify_filtered_results_fail")
            raise AssertionError("Filtered flight verification errors:\n" + "\n".join(errors))

        logger.info("Filtered flight results verified successfully")
