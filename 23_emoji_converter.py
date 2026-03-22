message = input("> ")

words = message.split(' ')  # split sentence by space

emojis = {
    ":)": "😄",
    ":(": "😞"
}

output = ""

for word in words:
    output += emojis.get(word, word) + " "  # replace if match found

print(output)