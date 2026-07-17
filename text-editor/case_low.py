def case_low(text):
    words = text.split()
    result = []
    for word in words:
        if word == "(low)":
            if len(result) > 0:
                result[-1] = result[-1].lower()
        else:
                result.append(word)
    return " ".join(result)
print(case_low("HELLO (low) world"))
