def compress_text(text):
    if not text:
        return ""

    compressed_text = ""
    current_character = text[0]
    count = 1

    for character in text[1:]:
        if character == current_character:
            count += 1
        else:
            compressed_text += f"{current_character}{count}"
            current_character = character
            count = 1

    compressed_text += f"{current_character}{count}"
    return compressed_text


text = input("Enter text to compress: ")
print(compress_text(text))
