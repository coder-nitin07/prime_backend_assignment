def get_token(client, email, password):
    response = client.post("/api/v1/auth/login", json={
        "email": email,
        "password": password
    })
    return response.json()["access_token"]


def test_task_ownership(test_client):

    # Register user A
    test_client.post("/api/v1/auth/register", json={
        "email": "userA@example.com",
        "password": "123456"
    })

    tokenA = get_token(test_client, "userA@example.com", "123456")

    # Create task as A
    response = test_client.post(
        "/api/v1/tasks/",
        headers={"Authorization": f"Bearer {tokenA}"},
        json={"title": "User A Task"}
    )

    task_id = response.json()["id"]

    # Register user B
    test_client.post("/api/v1/auth/register", json={
        "email": "userB@example.com",
        "password": "123456"
    })

    tokenB = get_token(test_client, "userB@example.com", "123456")

    # Try accessing A's task as B
    response = test_client.get(
        f"/api/v1/tasks/{task_id}",
        headers={"Authorization": f"Bearer {tokenB}"}
    )

    assert response.status_code == 403