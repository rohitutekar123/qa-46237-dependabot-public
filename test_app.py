import requests


def test_import():
    assert requests.Request("GET", "https://example.com").prepare().method == "GET"
