from datetime import datetime

timeNow =  datetime.now()
print(timeNow)

dayPhase = timeNow.strftime("%p")
dayTime = int(timeNow.strftime("%I"))
print(dayPhase)
print(dayTime)

if dayPhase == "AM":
    if dayTime < 12:
        print("Good Morning!!")
    else:
        print("Good Afternoon!!")
else:
    if dayTime < 8:
        print("Good Evening!!")
    else:
        print("Good Night!!")