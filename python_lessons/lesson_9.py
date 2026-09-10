def add_numbers(a,b):
    return a + b 
addition = add_numbers(2,3)
print(addition)
faqs = {
    "what time does school open": "The school opens at 8:00 AM.",
    "what time does school close": "The school closes at 3:00 PM."
}
def get_answer(question):
    if question.lower() in faqs:
        return faqs[question.lower()]
    else:
        return "I don't have the question right now"
print(get_answer("what time does school open"))
print(get_answer("hello"))

