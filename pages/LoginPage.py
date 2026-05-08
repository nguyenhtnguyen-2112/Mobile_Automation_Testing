import logging
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import NoSuchElementException

from pages.BasePage import BasePage

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    def __init__(self, driver, platform: str):
        super().__init__(driver, platform)

    # ---- Locators ----
    def email_or_phone_option(self):
        return (
            (AppiumBy.XPATH, '//android.view.View[@resource-id="login_register_email_or_phone_button"]')
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "EmailOrPhoneOption")
        )

    def email_or_phone_field(self):
        return (
            (AppiumBy.XPATH,
             '//*[@resource-id="com.traveloka.android:id/user_account"]//*[@resource-id="com.traveloka.android:id/edit_text_field"]')
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "EmailOrPhoneField")
        )

    def password_field(self):
        return (
            (AppiumBy.XPATH,
             '//*[@resource-id="com.traveloka.android:id/input_password"]//*[@resource-id="com.traveloka.android:id/edit_text_field"]')
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "PasswordField")
        )

    def onboard_button(self):
        return (
            (AppiumBy.ID, "com.traveloka.android:id/on_board_button_continue")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "ContinueButton")
        )

    def continue_button(self):
        return (
            (AppiumBy.XPATH, '//android.view.View[@resource-id="button_continue"]')
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "ContinueButton")
        )

    def error_alert(self):
        return (
            (AppiumBy.ID, "com.traveloka.android:id/notification_card_view")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "ErrorAlert")
        )

    def skip_button(self):
        return (
            (AppiumBy.ID, "com.traveloka.android:id/button_skip")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "SkipButton")
        )

    def other_choice_button(self):
        return (
            (AppiumBy.ID, "com.traveloka.android:id/button_onboarding_secondary")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "OtherChoice")
        )

    def currency_dropdown(self):
        return (
            (AppiumBy.XPATH,
             "//android.view.ViewGroup[@resource-id='com.traveloka.android:id/input_currency']//android.widget.FrameLayout[@resource-id='com.traveloka.android:id/widget_view']")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "CurrencyDropdown")
        )

    def currency_option(self, option: str):
        return (
            (AppiumBy.XPATH,
             f'//android.widget.TextView[@resource-id="com.traveloka.android:id/text_view_currency_name" and @text="{option}"]')
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "CurrencyOption")
        )

    def language_dropdown(self):
        return (
            (AppiumBy.XPATH,
             "//android.view.ViewGroup[@resource-id='com.traveloka.android:id/input_language']//android.widget.FrameLayout[@resource-id='com.traveloka.android:id/widget_view']")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "LanguageDropdown")
        )

    def language_option(self, option: str):
        return (
            (AppiumBy.XPATH,
             f'//android.widget.TextView[@resource-id="com.traveloka.android:id/language_name" and @text="{option}"]')
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "LanguageOption")
        )

    def sign_up_button(self):
        return (
            (AppiumBy.XPATH, '//*[@text="Đăng ký"]')
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "SignUp")
        )

    def home_screen(self):
        return (
            (AppiumBy.ID, "com.traveloka.android:id/layout_home")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "HomeScreen")
        )

    def verification_form_title(self):
        return (
            (AppiumBy.ID, "com.traveloka.android:id/text_view_dialog_name_title")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "VerificationTitle")
        )

    def verification_form_body(self):
        return (
            (AppiumBy.ID, "com.traveloka.android:id/text_view_dialog_body")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "VerificationBody")
        )

    def verification_input_field(self):
        return (
            (AppiumBy.ID, "com.traveloka.android:id/edit_text_field")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "VerificationInput")
        )

    def verification_send_button(self):
        return (
            (AppiumBy.ID, "com.traveloka.android:id/button_dialog_send")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "VerifySend")
        )

    def verification_close_button(self):
        return (
            (AppiumBy.ID, "com.traveloka.android:id/image_view_close")
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "VerifyClose")
        )

    def continue_with_email_option(self):
        return (
            (AppiumBy.XPATH, '//android.widget.TextView[@text="Tiếp tục với email/số điện thoại"]')
            if self.platform == "android"
            else (AppiumBy.ACCESSIBILITY_ID, "ContinueWithEmail")
        )

    # ---- Actions ----
    def go_to_login(self):
        logger.info("Navigating to login screen")
        self.click(self.currency_dropdown())
        self.scroll_to_element(self.currency_option("Vietnamese Dong")).click()
        self.click(self.language_dropdown())
        self.click(self.language_option("Tiếng Việt"))
        self.click(self.onboard_button())
        self.click(self.skip_button())
        self.click(self.other_choice_button())
        self.click(self.email_or_phone_option())

    def input_email_or_phone(self, account: str):
        logger.info(f"Entering email/phone: {account}")
        self.type_text(self.email_or_phone_field(), account)

    def input_password(self, password: str):
        logger.info("Entering password")
        self.type_text(self.password_field(), password)

    def click_sign_in_button(self):
        logger.info("Clicking sign in button")
        self.click(self.continue_button())

    def click_continue_with_email_option(self):
        logger.info("Clicking continue with email option")
        self.click(self.continue_with_email_option())

    # ---- Verifications ----
    def is_sign_up_button_displayed(self) -> bool:
        return self.is_visible(self.sign_up_button())

    def is_error_alert_displayed(self) -> bool:
        return self.is_visible(self.error_alert())

    def verify_verification_form(self):
        errors = []

        try:
            title = self.find(self.verification_form_title())
            if title.text != "Xác thực tài khoản của bạn":
                errors.append(f"Unexpected title: {title.text}")
        except NoSuchElementException:
            errors.append("Title not found")

        try:
            body = self.find(self.verification_form_body())
            if "mã xác minh" not in body.text:
                errors.append(f"Body text missing 'mã xác minh'. Actual: {body.text}")
        except NoSuchElementException:
            errors.append("Body text element not found")

        try:
            input_field = self.find(self.verification_input_field())
            if not input_field.is_displayed():
                errors.append("Input field is not displayed")
        except NoSuchElementException:
            errors.append("Input field not found")

        try:
            verify_btn = self.find(self.verification_send_button())
            if verify_btn.text != "XÁC THỰC":
                errors.append(f"Unexpected verify button text: {verify_btn.text}")
        except NoSuchElementException:
            errors.append("Verify button not found")

        try:
            close_btn = self.find(self.verification_close_button())
            if not close_btn.is_displayed():
                errors.append("Close button is not displayed")
        except NoSuchElementException:
            errors.append("Close button not found")

        if errors:
            self.take_screenshot("verify_verification_form_fail")
            raise AssertionError("Verification form errors:\n" + "\n".join(errors))

        logger.info("Verification form displayed correctly")

    def verify_login_success(self) -> str:
        logger.info("Verifying login success...")
        self.dismiss_tooltips()

        if self.is_visible(self.verification_form_title()):
            logger.info("Login success: Verification form displayed")
            self.verify_verification_form()
            return "verification"
        elif self.is_visible(self.home_screen()):
            logger.info("Login success: Home screen displayed")
            return "home"

        self.take_screenshot("login_failed")
        raise AssertionError("Login failed: Neither verification form nor home screen appeared")
