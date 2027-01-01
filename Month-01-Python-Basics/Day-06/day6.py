# Function


def greet(name):
    print("hello", name)


greet("rahul")
greet("sachin")
greet("tushar")


# Return function


def add(a, b):
    return a + b


result = add(10, 20)
print(result)

# jarvish answer function

jarvish = {
    "hello": "hello rahul",
    "your name": "i'm jarvish",
    "born": "i was born in 31st dec 2k26",
    "your work": "i'm your personal assistant",
    "college": "piemr",
}


def answer(question):
    return jarvish.get(
        question, "i dont understand your question, please ask me something else"
    )


print(answer("hello"))
print(answer("your name"))
print(answer("born"))
print(answer("your work"))
print(answer("college"))
