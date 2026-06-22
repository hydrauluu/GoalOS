from __future__ import annotations

import httpx

from bot.config import bot_settings

_client: httpx.AsyncClient | None = None


def get_client() -> httpx.AsyncClient:
    global _client
    if _client is None or _client.is_closed:
        _client = httpx.AsyncClient(base_url=bot_settings.API_BASE_URL, timeout=10.0)
    return _client


async def close_client() -> None:
    global _client
    if _client and not _client.is_closed:
        await _client.aclose()


async def get_or_create_user(telegram_id: int, username: str | None, first_name: str | None) -> dict:
    client = get_client()
    # сначала пробуем получить
    resp = await client.get(f"/users/by-telegram/{telegram_id}")
    if resp.status_code == 200:
        return resp.json()
    # если нет — создаём
    resp = await client.post("/users/", json={
        "telegram_id": telegram_id,
        "username": username,
        "first_name": first_name,
    })
    resp.raise_for_status()
    return resp.json()


async def create_transaction(user_id: int, payload: dict) -> dict:
    client = get_client()
    resp = await client.post(f"/users/{user_id}/transactions/", json=payload)
    resp.raise_for_status()
    return resp.json()


async def list_transactions(user_id: int, limit: int = 5) -> dict:
    client = get_client()
    resp = await client.get(f"/users/{user_id}/transactions/", params={"limit": limit})
    resp.raise_for_status()
    return resp.json()


async def list_goals(user_id: int) -> list:
    client = get_client()
    resp = await client.get(f"/users/{user_id}/goals/")
    resp.raise_for_status()
    return resp.json()


async def list_income(user_id: int) -> list:
    client = get_client()
    resp = await client.get(f"/users/{user_id}/income/", params={"active_only": True})
    resp.raise_for_status()
    return resp.json()
