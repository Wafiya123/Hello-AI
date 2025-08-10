print("Hello...!!! I am AI Bot. Whats your name?")
name=input()
print("nice to meet you, {name}")
print("How are you feeling today? (Good/Bad):")
mood=input().lower()
if mood=="Good":
    print("I'm happy to hear that")
elif mood=="Bad":
    print("Sorry to hear that.")
else:
    print("Oh...!! I see.")
print(" Its was nice meeting you buddy...")