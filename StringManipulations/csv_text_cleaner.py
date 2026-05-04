def clean_csv_text(text):
    cleaned_text = text.replace("!!", "")
    cleaned_text = cleaned_text.replace(",,", ",")

    parts = cleaned_text.split(",")
    cleaned_parts = []

    for part in parts:
        normalized_part = " ".join(part.strip().split())
        if normalized_part:
            cleaned_parts.append(normalized_part)

    return ", ".join(cleaned_parts)


text = input("Enter messy CSV text: ")
print(clean_csv_text(text))
