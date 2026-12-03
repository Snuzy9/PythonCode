import keyword

name = input("Enter your name: ")
skill = input("Enter the skill you want to learn: ")
target_month = input("Enter your target month: ")

daily_minutes = 30

print("\n--- Skill Learning Plan ---\n")

print("Name:", name)
print("Skill:", skill)
print("Target Month:", target_month)
print("Daily Practice Minutes:", daily_minutes)

print("Keep practicing every day,", end=" ")
print("and you will master it!")

print("Python Reserved Keywords:", keyword.kwlist)