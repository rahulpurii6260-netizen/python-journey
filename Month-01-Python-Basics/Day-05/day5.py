# tuple
days = ("Monday", "Tuesday", "Wednesday")
print(days)

print(days[0])
print(days[1])
print(days[-1])

print(len(days))

for day in days:
    print(day)

# Dictionary
student = {"name": "Rahul", "age": 20, "city": "Indore"}
print(student)

print(student["name"])
print(student["age"])
print(student["city"])

student["college"] = "PIEMR"
student["religion"] = "HINDU"
student["caste"] = "OBC"
print(student)

# jarvish dictionary
jarvish = {
    "hello": "hello rahul",
    "your name": "i'm jarvish",
    "born": "i was born in 31st dec 2k26",
    "your work": "i'm your personal assistant",
    "college": "piemr",
}
question = input("ask me anything: ").lower()
print(jarvish.get( question, "i dont undertand your question, please ask me something else"))
