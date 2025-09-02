from httpx import AsyncClient


async def test_register_user(async_client: AsyncClient):
    response = await async_client.post("/auth/register",  json={
        "email": "kot@pes.com",
        "password": "kotopes"
    })

    assert response.status_code == 200
