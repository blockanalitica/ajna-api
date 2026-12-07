import pytest


@pytest.mark.django_db
def test_pools_uses_default_days_ago_when_empty(client):
    response = client.get("/v2/ethereum/pools/", {"days_ago": ""})

    assert response.status_code == 200
    assert response.json()["results"] == []
