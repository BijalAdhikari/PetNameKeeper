petName = []

def showPets(pets):
    Counter = 0
    for e in pets:
            while True:
                print(Counter, ":", e)
                Counter += 1


while True:
    print("options")
    print("if you want to add type 'add' ")
    print("if you want to remove type 'remove' ")
    print("if you want to quit type 'quit' ")
    print("if you want to show type 'show' ")
    choice = input("\npick one: ")
    if choice == "add":
        afapn = input("what pet name do you want: ")
        print("Your pet is revived by a witch")
        petName.append(afapn)
    elif choice == "show":
        if len(petName) == 0:
            print("There is no pet names to show you")
        else:
             showPets(pets=petName)
    elif choice == "quit":
         print("Goodbye")
         break
    elif choice == "remove":
        if len(petName) == 0:
              print("There is no pets to remove ")
        else:
            showPets(pets=petName)
            afan = int(input("Which pet name to Kill: "))
            print("They are killed 🥷")
            petName.pop(afan)
    else:
         print("that is not a vaild choice ")