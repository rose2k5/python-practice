# while loop exercise
count = 1
while count <= 100:
    print(count)
    count = count * 2

# slicing
word = "Python"
print(word[0:3])

full_name = "Rameh Musa"
print(full_name[6:10])

# strings.strip method
sentence = "  Python is Fun  "
result = sentence.strip()
print(result)

# slicing + strings + loop
sentence = "python is fun"
split_sentence = sentence.split()
for words in split_sentence:
    print(words)

sentence = "Python is an amazing and powerful language"
split_sentence = sentence.split()
for words in split_sentence:
    if len(words) > 4:
        print(words)
