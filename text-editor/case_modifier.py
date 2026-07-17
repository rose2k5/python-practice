def apply_case_modifiers(text):
    words = text.split()
    result = [] 
    for word in words:
        print("Current word:", word)
        if word == "(up)":
            if len(result) > 0:
        
                result[-1] = result[-1].upper()
        else:
            result.append(word)
    return " ".join(result)
print(apply_case_modifiers("hello world (up)"))