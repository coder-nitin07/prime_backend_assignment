def test_register(test_client):
    response = test_client.post("/api/v1/auth/register", json={
        "email": "pytestuser@example.com",
        "password": "test1234"
    })

    assert response.status_code == 201
    assert response.json()["email"] == "pytestuser@example.com"


def test_login(test_client):
    response = test_client.post("/api/v1/auth/login", json={
        "email": "pytestuser@example.com",
        "password": "test1234"
    })

    assert response.status_code == 200
    assert "access_token" in response.json()