import asyncio


async def download_dataset(name):
    print(f"Downloading {name}...")
    await asyncio.sleep(1)


async def main():
    datasets = ["dataset1", "dataset2", "dataset3"]
    await asyncio.gather(*(download_dataset(dataset) for dataset in datasets))
    print("All downloads complete.")


if __name__ == "__main__":
    asyncio.run(main())
