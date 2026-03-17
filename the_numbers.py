text = "16 9 3 15 3 20 6 { 20 8 5 14 21 13 2 5 18 19 13 1 19 15 14 }"

result = ""

for token in text.split():
    if token.isdigit():
        result += chr(int(token) + 64)
    else:
        result += token

print(result)
