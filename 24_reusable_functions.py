def emoji_converter(message):
    words = message.split(' ')  # split sentence into words

    emojis = {
        ":)": "😄",
        ":(": "😞"
    }

    output = ""

    for word in words:
        output += emojis.get(word, word) + " "  # replace if emoji exists

    return output


message = input("> ")
print(emoji_converter(message))