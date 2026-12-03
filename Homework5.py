homework_time = int(input("Enter your homework time in minutes: "))

if homework_time > 60:
    plan = "Long homework plan: Do the hardest subject first and take a short break."
else:
    plan = "Short homework plan: Finish your homework right away."

print(plan)

free_time = int(input("Enter your free time in minutes: "))

if free_time > 0:
    print("Reminder: Enjoy your free time!")

print("Summary:", homework_time, "minutes of homework |", plan, "| Free time:", free_time, "minutes")