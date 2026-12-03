approved_apps = ["MathHelper", "ScienceLab", "ReadSmart"]
restricted_apps = ["GameZone", "ChatNow", "VideoHub"]

READ = 1
WRITE = 2
EXECUTE = 4

app_name = input("Enter the app name: ")
student_id = 101

is_valid_app = type(app_name) is str and app_name is not None
is_allowed = app_name in approved_apps and app_name not in restricted_apps

permissions = READ | WRITE
print("Permissions in binary:", bin(permissions))

has_read = (permissions & READ) == READ
has_write = (permissions & WRITE) == WRITE
print("Read permission:", has_read)
print("Write permission:", has_write)

shifted_left = permissions << 1
shifted_right = permissions >> 1
print("Left shifted bits:", bin(shifted_left))
print("Right shifted bits:", bin(shifted_right))

if is_valid_app and is_allowed:
    print("Access granted to", app_name)
else:
    print("Access denied to", app_name)
