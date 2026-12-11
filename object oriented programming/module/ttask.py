from datetime import datetime
# now = datetime.now()
# print(now)

#task 2
now = datetime.now()
human = now.strftime("%Y-%m-%d" \
"%H:%M:%S")
print(human)
print(now.strftime("%A,%d %B %Y"))