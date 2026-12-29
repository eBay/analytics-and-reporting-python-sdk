# Analytics and Reporting Python SDK

Python client for the eBay Sell Analytics API.

## Requirements

- Python 3.9 or later
- An eBay user access token for the APIs you call

## Installation

Install from [PyPI](https://pypi.org/project/ebay-analytics-and-reporting-python-sdk/):

```bash
pip install ebay-analytics-and-reporting-python-sdk
```

## Usage

```python
from ebay_analytics_and_reporting import AnalyticsAndReportingClient, AnalyticsAndReportingConfiguration

config = AnalyticsAndReportingConfiguration()
config.set_access_token("<user access token>")
client = AnalyticsAndReportingClient(config)
```

The facade exposes `client.analytics`. Pass the token at runtime. Do not commit it.

## Support

Questions and defects can be reported through this repository's issue tracker.

## License

This project is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
