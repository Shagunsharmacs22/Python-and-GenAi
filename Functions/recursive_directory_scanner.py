import os


def scan_directory(path):
    file_paths = []

    for item in os.listdir(path):
        full_path = os.path.join(path, item)

        if os.path.isdir(full_path):
            file_paths.extend(scan_directory(full_path))
        else:
            file_paths.append(full_path)

    return file_paths


directory_path = input("Enter directory path to scan: ")

if os.path.isdir(directory_path):
    print(scan_directory(directory_path))
else:
    print("Invalid directory path")
