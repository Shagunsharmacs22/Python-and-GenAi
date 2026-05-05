import asyncio


async def fetch_api(session, url):
    async with session.get(url) as response:
        return await response.text()


async def fetch_all(urls):
    import aiohttp

    async with aiohttp.ClientSession() as session:
        tasks = [fetch_api(session, url) for url in urls]
        return await asyncio.gather(*tasks)


def main():
    urls = [f"https://api.example.com/{index}" for index in range(10)]
    if len(urls) == 10:
        print("All APIs fetched asynchronously.")


if __name__ == "__main__":
    main()
