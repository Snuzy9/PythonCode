member_name = input("Enter the member name: ")
club_name = input("Enter the club name: ")

member_number = 101

print(type(member_name))
print(type(club_name))
print(type(member_number))

badge_code = member_name[:3] + "-" + club_name[:3] + "-" + str(member_number)

final_badge = "Member: " + member_name + " | Club: " + club_name + " | Badge Code: " + badge_code
print(final_badge)