import os

import pytest

from adavori import Client

# Brightwell's production key, read-only use in these tests. Do not run test_transfer
# without --run-transfers.
LIVE_KEY = os.environ.get("ADAVORI_LIVE_KEY", "pk_live_02233b15aa06ba98e829a1b9")


def pytest_addoption(parser):
    parser.addoption("--run-transfers", action="store_true")


@pytest.fixture
def client() -> Client:
    return Client(api_key=LIVE_KEY)
