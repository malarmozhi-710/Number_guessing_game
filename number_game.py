print(" Think of a number between 1 and 10.")
print("I will try to find it")
print("Answer with yes or no.")

answer = input("Is your number less than 6? ")

if answer.lower() == "yes":

    answer = input("Is your number less than 3? ")

    if answer.lower() == "yes":

        answer = input("Is your number 1? ")

        if answer.lower() == "yes":
            print("Your number is 1")
        else:
            answer = input("Is your number 2? ")
            if answer.lower() == "yes":
                print("Your number is 2")

    else:

        answer = input("Is your number 4? ")

        if answer.lower() == "yes":
            print(" Your number is 4")
        else:
            print(" Your number is 5")

else:

    answer = input("Is your number less than 8? ")

    if answer.lower() == "yes":

        answer = input("Is your number 6? ")

        if answer.lower() == "yes":
            print(" Your number is 6")
        else:
            print(" Your number is 7")

    else:

        answer = input("Is your number 9? ")

        if answer.lower() == "yes":
            print(" Your number is 9")
        else:
            print(" Your number is 10")