import pytest


@pytest.mark.django_db
@pytest.mark.parametrize("version", ["v2", "v4"])
def test_search_rejects_nul_character(client, version):
    response = client.get(f"/{version}/ethereum/search/", {"search": "a\x00b"})

    assert response.status_code == 400


@pytest.mark.django_db
@pytest.mark.parametrize("version", ["v2", "v4"])
def test_search_returns_empty_results(client, version):
    response = client.get(f"/{version}/ethereum/search/", {"search": "abc"})

    assert response.status_code == 200
    assert response.json() == {"pools": [], "tokens": []}
