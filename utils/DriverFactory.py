import json
import logging
import os
import re

from appium import webdriver
from appium.options.common import AppiumOptions

from utils.constants import APPIUM_SERVER_URL

logger = logging.getLogger(__name__)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _resolve_env_vars(value):
    """Resolve ${VAR_NAME:default_value} placeholders in config values."""
    if not isinstance(value, str):
        return value
    pattern = r'\$\{([^:}]+)(?::([^}]*))?\}'
    def replacer(match):
        var_name = match.group(1)
        default = match.group(2) if match.group(2) is not None else ""
        return os.environ.get(var_name, default)
    return re.sub(pattern, replacer, value)


def create_driver(platform_name):
    platform_name = platform_name.lower()

    config_override = os.environ.get('APPIUM_CONFIG')
    if config_override:
        config_path = os.path.join(BASE_DIR, 'config', config_override)
    elif platform_name == "android":
        config_path = os.path.join(BASE_DIR, 'config', 'android.json')
    elif platform_name == "ios":
        config_path = os.path.join(BASE_DIR, 'config', 'ios.json')
    else:
        raise ValueError(f"Unsupported platform: '{platform_name}'. Must be 'android' or 'ios'.")

    with open(config_path, encoding='utf-8') as f:
        desired_caps = json.load(f)

    # Resolve environment variable placeholders
    for key in desired_caps:
        desired_caps[key] = _resolve_env_vars(desired_caps[key])

    options = AppiumOptions()
    for key, value in desired_caps.items():
        options.set_capability(key, value)

    server_url = os.environ.get('APPIUM_SERVER_URL', APPIUM_SERVER_URL)

    logger.info(f"Creating driver for {platform_name} on {server_url}")
    logger.info(f"Capabilities: {desired_caps}")
    return webdriver.Remote(server_url, options=options)
