week1 = 75
week2 = 80
week3 = 65
week4 = 80
family_members = 4

cost_per_person = (week1 + week2 + week3 + week4) / family_members
print("Cost per person:", cost_per_person)

items = int(input("Enter the number of grocery items: "))
if items % family_members == 0:
    share_result = "Items can be shared equally"
else:
    share_result = "Items cannot be shared equally"
print(share_result)

avg = (week1 + week2 + week3 + week4) / 4
store1 = 70
store2 = 85
store3 = 90

if avg > store1 and avg > store2 and avg > store3:
    comparison = "Higher than all three stores"
elif avg > store1 and avg > store2:
    comparison = "Higher than store 1 and store 2"
elif avg > store1 and avg > store3:
    comparison = "Higher than store 1 and store 3"
elif avg > store2 and avg > store3:
    comparison = "Higher than store 2 and store 3"
elif avg > store1:
    comparison = "Higher than store 1"
elif avg > store2:
    comparison = "Higher than store 2"
elif avg > store3:
    comparison = "Higher than store 3"
else:
    comparison = "Lower than or equal to all three stores"

print("Summary:", cost_per_person, "|", share_result, "|", comparison)