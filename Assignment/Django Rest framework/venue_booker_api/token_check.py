"""Check token authentication against a running local Django server."""

import getpass
import json
import os
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def main():
    base_url = os.environ.get("VENUE_API_BASE_URL", "http://127.0.0.1:8000")
    password = os.environ.get("ASHA_PASSWORD") or getpass.getpass(
        "Password for asha_organiser: "
    )

    token_body = urlencode(
        {"username": "asha_organiser", "password": password}
    ).encode()
    token_request = Request(
        f"{base_url}/api/token/",
        data=token_body,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    with urlopen(token_request) as response:
        token_key = json.load(response)["token"]

    venue_request = Request(
        f"{base_url}/api/venues/",
        headers={"Authorization": f"Token {token_key}"},
    )
    with urlopen(venue_request) as response:
        print(response.status)

    invalid_request = Request(
        f"{base_url}/api/venues/",
        headers={"Authorization": "Token invalid-token"},
    )
    try:
        with urlopen(invalid_request) as response:
            print(response.status)
    except HTTPError as error:
        print(error.code)


if __name__ == "__main__":
    main()
