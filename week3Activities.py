i = 1
for i in range(11):
    print(i, end=", ")
    i = i + 1

print("\n")

for number in range(9,49):
    if number % 2 == 0:
        print(number, end=", ")

userAnswered = False
while userAnswered == False:
    userAnswer = input("\nDelete Entry? (Y/N):\n")
    if userAnswer == 'Y' or 'y':
        print("Entry Deleted.")
        userAnswered = True
    elif userAnswer == 'N' or 'n':
        print("Entry not deleted.")
        userAnswered = True