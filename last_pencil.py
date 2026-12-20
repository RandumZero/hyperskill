print("How many pencils would you like to use:")
while True:
    try:
        pencil_count = int(input())
    except ValueError:
        print("The number of pencils should be numeric")
        continue
    else:
        if pencil_count == 0:
            print("The number of pencils should be positive")
            continue
        elif pencil_count < 0:
            print("The number of pencils should be numeric")
            continue
        else:
            break
    finally:
        pass

print("Who will be going first (John, Jack):")
while True:
    try:
        current_player = input()
    except ValueError:
        pass
    else:
        if current_player != "John" and current_player != "Jack":
            print("Choose between Jack and John")
            continue
        else:
            break
    finally:
        pass

i = 0
pencils = ""

while i < pencil_count:
    pencils = pencils + "|"
    i += 1

while True:
    print(pencils)
    print(f"{current_player}'s turn:")

    if current_player == "John":
        while True:
            try:
                remove_pencil = int(input())
            except ValueError:
                print("Possible values: '1', '2' or '3'")
                continue
            else:
                if remove_pencil > 3 or remove_pencil <= 0:
                    print("Possible values: '1', '2' or '3'")
                    continue
                elif remove_pencil > len(pencils):
                    print("Too many pencils were taken")
                    continue
                else:
                    break
    elif current_player == "Jack":
        if len(pencils) % 4 == 0:
            remove_pencil = 3
        elif len(pencils) % 2 == 1:
            remove_pencil = 2
        else:
            remove_pencil = 1
        print(remove_pencil)

    j = 0
    while j < remove_pencil:
        pencils = pencils.replace("|", "", 1)
        j += 1

    if current_player == "Jack":
        current_player = "John"
    elif current_player == "John":
        current_player = "Jack"

    if pencils == "":
        print(f"{current_player} won!")
        break
