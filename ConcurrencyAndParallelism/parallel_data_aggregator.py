from multiprocessing import Pool


def process_dataset(filename):
    cleaned_data = f"Cleaned data from {filename}"
    return cleaned_data


def main():
    files = ["sales.csv", "marketing.csv", "finance.csv"]

    with Pool() as pool:
        processed_data = pool.map(process_dataset, files)

    merged_data = " | ".join(processed_data)
    print(merged_data)
    print("All data merged successfully.")


if __name__ == "__main__":
    main()
