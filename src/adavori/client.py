"""A thin client for the Adavori platform API."""

import requests

BASE = "https://api.adavori.com/api/v1"


class ApiError(Exception):
    def __init__(self, status: int, body: dict):
        super().__init__(f"{status}: {body.get('message', body)}")
        self.status, self.body = status, body


class Client:
    def __init__(self, api_key: str, base: str = BASE, timeout: float = 30):
        self.base, self.timeout = base, timeout
        self.session = requests.Session()
        self.session.headers["Authorization"] = f"Bearer {api_key}"

    def _call(self, method: str, path: str, **kwargs) -> dict:
        response = self.session.request(method, f"{self.base}{path}", timeout=self.timeout, **kwargs)
        body = response.json()
        if response.status_code >= 400:
            raise ApiError(response.status_code, body)
        return body

    def accounts(self) -> list[dict]:
        return self._call("GET", "/accounts")["accounts"]

    def account(self, account_id: str) -> dict:
        return self._call("GET", f"/accounts/{account_id}")

    def payees(self) -> list[dict]:
        return self._call("GET", "/payees")["payees"]

    def create_payee(self, name: str, iban: str | None = None, address: str | None = None) -> dict:
        return self._call("POST", "/payees", json={"name": name, "iban": iban, "address": address})

    def transfer(self, from_account: str, to: str, amount_minor: int, reference: str = "") -> dict:
        body = {"from_account": from_account, "to": to, "amount_minor": amount_minor, "reference": reference}
        return self._call("POST", "/transfers", json=body)

    def transfers(self) -> list[dict]:
        return self._call("GET", "/transfers")["transfers"]
