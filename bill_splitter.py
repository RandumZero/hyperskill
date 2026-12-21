# write your code here
import random

friends_number = int(input("Enter the number of friends joining (including you):"))

if friends_number <= 0:
    print("No one is joining for the party")
    exit()

i = 0
friends = {}
print("Enter the name of every friend (including you), each on a new line:\n")
while i < friends_number:
    friend_name = input()
    friends.update({friend_name: 0})
    i += 1

print("\nEnter the total bill value:")
bill_value = round(float(input()), 2)
equal_share = round(float(bill_value / friends_number), 2)

for value in friends:
    friends[value] = equal_share

print("\nDo you want to use the \"Who is lucky?\" feature? Write Yes/No:")
lucky_day = input()

if lucky_day == "Yes":
    lucky_person = random.choice(list(friends.keys()))
    print(f"\n{lucky_person} is the lucky one!")

    equal_share = round(float(bill_value / (friends_number - 1)), 2)

    for value in friends:
            friends[value] = equal_share

    friends.update({lucky_person: 0})
else:
    print("\nNo one is going to be lucky")

print(f"\n{friends}")
