# Mobile Automation Testing - Traveloka

Professional-grade Appium-based mobile automation testing framework for the Traveloka app on Android and iOS platforms.

## Project Structure

```
Mobile-Automation-Testing/
├── config/
│   ├── android.json         # Android device capabilities and environment placeholders
│   └── ios.json             # iOS device capabilities and environment placeholders
├── data/
│   └── accounts.json        # Test accounts with encrypted passwords (never commit plain text)
├── pages/
│   ├── BasePage.py          # Base page with reusable element actions and common utilities
│   ├── LoginPage.py         # Login page object with locators, actions, and verifications
│   └── FlightPage.py        # Flight search page object with locators, actions, and verifications
├── tests/
│   ├── LoginTest.py         # Login test cases with setup/teardown
│   └── FlightTest.py        # Flight search and filter test cases
├── utils/
│   ├── constants.py         # Global constants (timeouts, app IDs, server URL)
│   ├── DataUtils.py         # Password encryption/decryption utilities
│   └── DriverFactory.py     # Appium WebDriver initialization with config loading
├── screenshots/             # Test failure screenshots (auto-captured with timestamp)
├── run_tests.py             # Test suite runner with HTML-style report
├── requirements.txt         # Python package dependencies
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## Prerequisites

- **Python 3.10+** — Core runtime
- **Appium Server 2.x** — Mobile automation server
  ```bash
  npm install -g appium
  ```
- **Appium Drivers** — Platform-specific automation drivers
  ```bash
  appium driver install uiautomator2   # For Android
  appium driver install xcuitest       # For iOS
  ```
- **Android SDK** — For Android testing (emulator or physical device)
- **Xcode** — For iOS testing (macOS only)
- **Traveloka App** — Installed on test device or emulator

## Installation

### 1. Clone Repository
```bash
git clone <repo-url>
cd Mobile-Automation-Testing
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Start Appium Server
```bash
appium
```
Appium will start on `http://127.0.0.1:4723` by default.

## Configuration

### Device Capabilities
Edit `config/android.json` or `config/ios.json` to match your environment:

```json
{
  "appium:deviceName": "your-device-name",
  "appium:appPackage": "com.traveloka.android",
  "appium:appActivity": "com.traveloka.android.appentry.splash.AlternativeIconAlias"
}
```

### Environment Variables
Use environment variables to override configuration at runtime:

```powershell
# Windows
$env:PLATFORM="android"
$env:DEVICE_NAME="emulator-5554"
$env:APPIUM_SERVER_URL="http://127.0.0.1:4723"

# macOS/Linux
export PLATFORM="android"
export DEVICE_NAME="emulator-5554"
```

## Running Tests

### Run Entire Test Suite
```powershell
$env:PLATFORM="android"; python run_tests.py
```
Executes all configured tests in sequence with detailed reporting.

### Run Individual Test Class
```powershell
$env:PLATFORM="android"; python -m unittest tests.LoginTest
$env:PLATFORM="android"; python -m unittest tests.FlightTest
```

### Run Specific Test Method
```powershell
$env:PLATFORM="android"; python -m unittest tests.LoginTest.LoginTest.test_login_valid
$env:PLATFORM="android"; python -m unittest tests.FlightTest.FlightTest.test_search_and_filter_flights
```

### Run with iOS
```powershell
$env:PLATFORM="ios"; python run_tests.py
```

## Password Management

### Encoding Passwords
Passwords are stored encrypted in `accounts.json`. To encode a new password:

```powershell
python -c "from utils.DataUtils import encode; print(encode('MySecurePassword123'))"
```

### Updating Test Credentials
1. Encode your password using the command above
2. Update `data/accounts.json` with the encrypted password
3. Tests will automatically decrypt at runtime

### Security Best Practices
- ✅ **DO**: Store encrypted passwords in version control
- ✅ **DO**: Use environment variables for production credentials
- ❌ **DON'T**: Commit plain text passwords
- ❌ **DON'T**: Share encryption keys in code

## Architecture & Best Practices

### Page Object Model (POM)
Each page is represented by a Python class inheriting from `BasePage`:
- **Locators** — Element identifiers (XPath, ID, Accessibility ID)
- **Actions** — User interactions (click, type, scroll)
- **Verifications** — Assertions and status checks

### Cross-Platform Support
All pages handle both Android and iOS:
```python
def email_field(self):
    return (AppiumBy.XPATH, "...") if self.platform == "android" \
        else (AppiumBy.ACCESSIBILITY_ID, "EmailField")
```

### BasePage Utilities
Common element operations provided by `BasePage`:
- `find(locator)` — Find element with explicit wait
- `click(locator)` — Click element with retry logic
- `type_text(locator, text)` — Clear and type text
- `scroll_to_element(locator)` — Scroll until element visible
- `is_visible(locator)` — Check element visibility
- `take_screenshot(name)` — Capture screenshot with timestamp
- `dismiss_popup(locator)` — Gracefully close popups
- `dismiss_tooltips()` — Dismiss app tooltips

### Test Base Class
Inherit from `BaseTest` for automatic setup/teardown:
```python
class MyTest(BaseTest):
    def test_example(self):
        page = LoginPage(self.driver, self.platform)
        # test logic
```

**Built-in features:**
- ✅ Driver lifecycle management
- ✅ App reset between tests (clear cache, reinstall)
- ✅ Screenshot capture on failure
- ✅ Platform-specific app management

### Implicit vs Explicit Waits
- **Implicit waits** — Set globally in `BasePage.__init__()` (default: 10 seconds)
- **Explicit waits** — Used in `BasePage.wait_visible()` for critical operations

### Error Handling
Soft assertions collect all errors before failing:
```python
def verify_login_success(self):
    errors = []
    
    if not self.is_visible(self.home_screen()):
        errors.append("Home screen not found")
    if not self.is_visible(self.profile_icon()):
        errors.append("Profile icon not found")
    
    if errors:
        raise AssertionError("Login verification failed:\n" + "\n".join(errors))
```

## Test Execution Flow

### Single Test Execution
1. `setUpClass()` — Create driver (once per test class)
2. `setUp()` — Reset app (before each test)
3. Test method executes
4. `tearDown()` — Capture screenshot on failure
5. `tearDownClass()` — Quit driver (once per test class)

### Test Suite Execution
All tests execute in order with:
- ✅ Individual pass/fail status
- ✅ Execution time per test
- ✅ Total suite duration
- ✅ Summary report with emoji indicators

## Logging & Debugging

### Console Logs
All actions are logged with timestamps:
```
2026-05-08 14:23:45,123 [INFO] pages.LoginPage: Entering email/phone: user@example.com
2026-05-08 14:23:46,456 [INFO] pages.BasePage: Screenshot saved: screenshots/test_login_valid_20260508_142346.png
```

### Log Files
Logs are written to `test_report.log` for later analysis.

### Screenshots
Failure screenshots are saved to `screenshots/` with test method name and timestamp:
```
verify_login_success_20260508_142346.png
test_search_flight_20260508_142347.png
```

## Extending the Framework

### Adding a New Page
```python
from pages.BasePage import BasePage
from appium.webdriver.common.appiumby import AppiumBy

class BookingPage(BasePage):
    # Locators
    def payment_button(self):
        return (AppiumBy.ID, "com.traveloka.android:id/btn_pay") \
            if self.platform == "android" else (AppiumBy.ACCESSIBILITY_ID, "PayButton")
    
    # Actions
    def complete_payment(self, card_number):
        self.click(self.payment_button())
        self.type_text(self.card_number_field(), card_number)
    
    # Verifications
    def verify_confirmation_page(self):
        assert self.is_visible(self.confirmation_message())
```

### Adding Test Cases
```python
class BookingTest(BaseTest):
    def test_complete_booking(self):
        login_page = LoginPage(self.driver, self.platform)
        booking_page = BookingPage(self.driver, self.platform)
        
        login_page.go_to_login()
        login_page.complete_login()
        
        booking_page.complete_payment("4532123456789012")
        booking_page.verify_confirmation_page()
```

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| **Appium server not found** | Ensure Appium is running on `http://127.0.0.1:4723` |
| **Device not found** | Check `DEVICE_NAME` matches `adb devices` output |
| **Locator stale element** | Use `find_and_click()` instead of `click()` for flaky elements |
| **Timeout on element find** | Increase timeout parameter: `find(locator, timeout=20)` |
| **App crashes** | Check app logs: `adb logcat \| grep traveloka` |
| **Password decode error** | Ensure encrypted password matches encryption key |

### Debug Mode
Enable verbose logging:
```powershell
$env:APPIUM_LOG_LEVEL="debug"; appium
```

## Performance Tips

1. **Minimize Waits** — Use `is_visible()` before scrolling
2. **Reuse Driver** — Create once per test class, not per test
3. **Smart Waits** — Wait only for dynamic content, not static UI
4. **Batch Operations** — Group related actions to reduce app interactions

## CI/CD Integration

### GitHub Actions Example
```yaml
name: Run Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        env:
          PLATFORM: android
        run: python run_tests.py
```

## Contributing

1. Follow POM structure — All UI interactions in page objects
2. Add docstrings — Document complex test logic
3. Use type hints — Improve code clarity and IDE support
4. Encrypt sensitive data — No plain text credentials
5. Test on both platforms — Android and iOS support required

## Support & Resources

- **Appium Documentation** — https://appium.io/docs/en/2.0/
- **Python Selenium** — https://selenium-python.readthedocs.io/
- **XPath Tutorial** — https://www.w3schools.com/xml/xpath_intro.asp
- **Accessibility IDs** — https://appium.io/docs/en/2.0/guides/finding-elements/

## License

[Add your license here]

## Contact

For questions or support, contact [team email]