import pytest


def test_accounts(client):
    accounts = client.accounts()
    assert accounts and all(a["currency"] == "EUR" for a in accounts)


def test_account_by_id(client):
    first = client.accounts()[0]
    assert client.account(first["id"])["iban"] == first["iban"]


def test_transfer(client, request):
    if not request.config.getoption("--run-transfers"):
        pytest.skip("moves real money")
    source = max(client.accounts(), key=lambda a: a["balance_minor"])
    payee = client.payees()[0]
    made = client.transfer(source["id"], payee["id"], 100, reference="sdk integration test")
    assert made["status"] in ("pending", "held")
