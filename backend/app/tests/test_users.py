import pytest

@pytest.mark.asyncio
async def test_create_user(client):
    response = await client.post(
        "/users/",
        json={"name": "Test User", "email": "test@example.com"}
    )
    assert response.status_code == 201

@pytest.mark.asyncio
async def test_get_users(client):
    response = await client.get("/users/")
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_update_user(client):
    response = await client.put(
        "/users/1",
        json={"name": "Updated"}
    )
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_soft_delete_user(client):
    response = await client.delete("/users/1")
    assert response.status_code == 200
