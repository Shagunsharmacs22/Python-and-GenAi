def normalize_names(name_list):
    normalized_names = []

    for name in name_list:
        normalized_names.append(name.strip().lower())

    return normalized_names


print(normalize_names([" John ", "MARY", " Alex "]))
