team1 = 45
team2 = 60
team3 = 50
team4 = 40
team5 = 55

total_points = team1 + team2 + team3 + team4 + team5
average_points = total_points / 5
reward_stars = total_points // 10

print("Total Points:", total_points)
print("Average Points:", average_points)
print("Reward Stars:", reward_stars)

stars_per_box = 6
full_boxes = reward_stars // stars_per_box
leftover_stars = reward_stars % stars_per_box

print("Full Boxes:", full_boxes)
print("Leftover Stars:", leftover_stars)

last_week_points = 230
print("Higher than last week:", total_points > last_week_points)
print("Equal to last week:", total_points == last_week_points)
print("Lower than last week:", total_points < last_week_points)

bonus = 20
penalty = 10

total_points += bonus
print("Total after bonus:", total_points)

total_points -= penalty
print("Total after penalty:", total_points)