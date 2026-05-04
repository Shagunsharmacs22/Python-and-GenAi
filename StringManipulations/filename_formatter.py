def format_filename(filename):
    cleaned_name = " ".join(filename.split())
    cleaned_name = cleaned_name.replace(" ", "_").replace("_.", ".")
    return cleaned_name.lower()


filename = input("Enter filename: ")
print(format_filename(filename))
