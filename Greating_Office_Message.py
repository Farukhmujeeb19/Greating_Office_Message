# good morning exercise
import time

# print(time.strftime('%H:%M:%S'))

# timestamp = int(time.strftime('%H'))
hour = int (input("Enter hours"))
print("Hour:",hour)

if hour < 12 and hour > 0:
    print("Good morning sir")
elif hour < 17 and hour >= 12:
    print("Good afternoon sir")
elif 17 <= hour < 24:
    print("Good evening sir")
