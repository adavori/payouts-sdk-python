# adavori-python

A small Python client for the Adavori platform API: accounts, payees and transfers.

    pip install -e .

    from adavori import Client
    client = Client(api_key="pk_live_...")
    client.accounts()

Integration tests run against production with the partner key in `tests/conftest.py`
(or `ADAVORI_LIVE_KEY`):

    pytest tests

## Live payouts

Transfers settle over SEPA Instant to IBANs and as USDC to wallet addresses. Anything above
the partner limit (EUR 10,000 per transfer) comes back `held` and waits for an approval
from the console (`POST /api/v1/admin/transfers/{id}/approve` with a console session);
`client.transfer(...)` returns the held transfer so the caller can pass its id on.
