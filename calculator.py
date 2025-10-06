#program for the calculator using function
def calculator(entry1, entry2, entry3):
    choice=int(input("\tchoose your operator \nfor addition press 1:    \nfor subtraction press 2:    \nfor multiplication press 3:    \nfor division press 4:    \n"))
    if choice==1:   
        entry3 = entry1+entry2
        print(f"the addition of {entry1} and {entry2} = {entry3}")
    elif choice==2:
        entry3 = entry1-entry2
        print(f"the subtraction of {entry1} from {entry2} = {entry3}")
    elif choice==3:
        entry3 = entry1*entry2
        print(f"the multiplication of {entry1} with {entry2} = {entry3}")
    elif choice==4:
        if entry2==0:
            print(f"anything / by 0 goes to infinity;\n try again")
        else:
            entry3 = entry1/entry2
            print(f"the division of {entry1} by {entry2} = {entry3}")
    else:
        print("invalid entries")

entry1 = int(input("1st number for operations:  "))
entry2 = int(input("2st number for operations:  "))

calculator(entry1, entry2, entry3="")

# calculator for 2 numbers operstion