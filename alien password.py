#50 -
aliens = 2
password = "ATTACKING"
print("Quickly! Aliens are invading the planet.")
print("You need to activate the global defence platform")
print("Hope you know the password, for Earth's sake...")
print()
print("--------------------------------------------------")
print("      WELCOME TO THE GLOBAL DEFENCE NETWORK       ")
print("--------------------------------------------------")
print()
guess = input("Please enter the password: ").upper()
while guess != password:
    print()
    print("INCORRECT PASSWORD.")
    print()
    aliens = aliens ** 2
    print("There are", aliens, "aliens now on earth.")
    if aliens > 9000000000:
        break
    print()
    print("Password hint: what the aliens are doing")
    print()
    guess = input("Quick! Please enter the password.").upper()
if aliens > 9000000000:
    print("Noooooooooo! The aliens have outnumbered us. All is lost!")
else:
    print("Hooray! We won the fight and the world is saved!")
    
        
 
