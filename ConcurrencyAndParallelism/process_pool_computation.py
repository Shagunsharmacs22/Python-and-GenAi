from multiprocessing import Pool


def process_file(filename):
    return f"Processed {filename}"


def main():
    files = ["file1", "file2", "file3"]

    with Pool() as pool:
        results = pool.map(process_file, files)

    for result in results:
        print(result)


if __name__ == "__main__":
    main()
