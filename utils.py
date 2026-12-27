import asyncio
import httpx

async def fetch(client: httpx.AsyncClient, sem: asyncio.Semaphore, url: str):
    async with sem:
        resp = await client.get(url, timeout=10.0)
        resp.raise_for_status()
        return resp.json()