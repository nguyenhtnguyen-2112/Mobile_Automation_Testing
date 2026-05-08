import logging
import os
import sys
import unittest
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_report.log"),
            encoding="utf-8"
        )
    ]
)
logger = logging.getLogger(__name__)


def create_suite():
    suite = unittest.TestSuite()

    from tests.LoginTest import LoginTest
    from tests.FlightTest import FlightTest

    # LoginTest
    suite.addTest(LoginTest('test_login_invalid_account'))
    suite.addTest(LoginTest('test_login_valid'))

    # FlightTest (requires login)
    suite.addTest(FlightTest('test_search_flight_and_verify_results'))
    suite.addTest(FlightTest('test_search_and_filter_flights'))

    return suite


class TestResult(unittest.TextTestResult):
    def __init__(self, stream, descriptions, verbosity):
        super().__init__(stream, descriptions, verbosity)
        self.start_time = None
        self.test_results = []

    def startTest(self, test):
        self.start_time = datetime.now()
        super().startTest(test)

    def addSuccess(self, test):
        duration = (datetime.now() - self.start_time).total_seconds()
        self.test_results.append(("PASS", str(test), duration))
        super().addSuccess(test)

    def addFailure(self, test, err):
        duration = (datetime.now() - self.start_time).total_seconds()
        self.test_results.append(("FAIL", str(test), duration))
        super().addFailure(test, err)

    def addError(self, test, err):
        duration = (datetime.now() - self.start_time).total_seconds()
        self.test_results.append(("ERROR", str(test), duration))
        super().addError(test, err)

    def addSkip(self, test, reason):
        self.test_results.append(("SKIP", str(test), 0))
        super().addSkip(test, reason)

    def print_report(self):
        print("\n" + "=" * 70)
        print("TEST SUITE REPORT")
        print("=" * 70)
        print(f"{'Status':<8} {'Duration':<10} {'Test'}")
        print("-" * 70)
        for status, name, duration in self.test_results:
            icon = {"PASS": "✅", "FAIL": "❌", "ERROR": "⚠️", "SKIP": "⏭️"}.get(status, "?")
            print(f"{icon} {status:<6} {duration:>6.2f}s    {name}")
        print("-" * 70)

        total = len(self.test_results)
        passed = sum(1 for s, _, _ in self.test_results if s == "PASS")
        failed = sum(1 for s, _, _ in self.test_results if s == "FAIL")
        errors = sum(1 for s, _, _ in self.test_results if s == "ERROR")
        skipped = sum(1 for s, _, _ in self.test_results if s == "SKIP")
        total_time = sum(d for _, _, d in self.test_results)

        print(f"Total: {total} | Passed: {passed} | Failed: {failed} | Errors: {errors} | Skipped: {skipped}")
        print(f"Total time: {total_time:.2f}s")
        print("=" * 70)

        if failed + errors == 0:
            print("ALL TESTS PASSED!")
        else:
            print("SOME TESTS FAILED!")
        print("=" * 70)


class TestRunner(unittest.TextTestRunner):
    def __init__(self, **kwargs):
        kwargs['resultclass'] = TestResult
        super().__init__(**kwargs)

    def run(self, test):
        result = super().run(test)
        result.print_report()
        return result


if __name__ == "__main__":
    platform = os.environ.get('PLATFORM')
    if not platform:
        print("ERROR: Set PLATFORM environment variable first!")
        print("  PowerShell: $env:PLATFORM='android'; python run_tests.py")
        sys.exit(1)

    logger.info(f"Starting test suite on platform: {platform}")
    logger.info(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    suite = create_suite()
    runner = TestRunner(verbosity=2)
    result = runner.run(suite)

    sys.exit(0 if result.wasSuccessful() else 1)

