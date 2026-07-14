while True:
    user_reply = input("Do you like robots? (type yes, no, maybe or only the ones with lazer eyes)")
    if user_reply == "yes":
        print("Beep boop")
    elif user_reply == "maybe":
        print("Make up your mind, human.")
    elif user_reply == "only the ones with lazer eyes":
        print("Zzzap!")
    elif user_reply == "no":
        print("Well, we robots don't like you either.")
    else:
        print("Your human nonsense offends us.")
