import time 
print("____COUNTDOWN TIMER____")
seconds = int(input("Enter time in seconds: "))
if seconds <= 0:
    print("please enter a positive number.")
else:
    while seconds >0:
        minutes= seconds//60
        secs = seconds%60

        timer = f"{minutes:02d}:{secs:02d}"

        print(timer , end = "\r")
        time.sleep(1)
        seconds -=1

    print("00:00")
    print("Time's Up!")