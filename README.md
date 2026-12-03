# python-utils-64

A lightweight Python toolkit designed to streamline interactions with the Roblox ecosystem. This library provides efficient utilities for data parsing, API communication, and asset management automation.

## Features

*   **Roblox API Client:** Simplified wrappers for authenticated Roblox API requests, including cookie-based session management and X-CSRF-Token handling.
*   **Data Parsing:** Built-in utilities for handling complex Roblox JSON structures, specifically for catalog item metadata and user profile analytics.
*   **Rate-Limit Awareness:** Intelligent request throttling logic that respects Roblox's API rate limits to prevent IP blocks during bulk operations.
*   **Asset Utilities:** Automated functions for processing asset IDs and validating thumbnail availability directly from the Roblox CDN.

## Installation

Install the package via pip:

```bash
pip install python-utils-64
```

## Basic Usage

```python
from python_utils_64 import RobloxClient

# Initialize client with your .ROBLOSECURITY cookie
client = RobloxClient(cookie="YOUR_ROBLOSECURITY_COOKIE")

# Fetch user details by ID
user = client.get_user(12345678)
print(f"Username: {user.name}, Is Online: {user.is_online}")

# Get metadata for a catalog item
asset = client.get_asset_info(1818)
print(f"Item Name: {asset.name}, Price: {asset.price}")
```

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Distributed under the MIT License. See `LICENSE` for more information.