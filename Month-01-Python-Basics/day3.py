for i in range(1, 11):
    if i == 10:
        break
    print(i)


marks = 75
if marks >= 90:
    print("A+ grade")
elif marks >= 65:
    print("B+ grade")
else:
    print("C+ grade")

for i in range(1, 20):
    if i == 13:
        print(i)

        for i in range(1, 21):
            if i == 13:
                break
    print(i)


marks = 45
if marks >= 90:
    print("A")
elif marks >= 60:
    print("B")
elif marks >= 40:
    print("C")
else:
    print("Fail")


for i in range(1, 11):
    if i == 3 or i == 7:
        continue
        print(i)

# Day 3: break, continue and elif
# break = loop rok do
# continue = round skip karo
# elif = dusri condition check karo