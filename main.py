def check_age():
    try:
        age = int(input("Enter your age: "))
        if age < 0:
            print("Invalid age! Age cannot be negative.")
        else:
            if age % 2 == 0:
                print("Age is even.")
            else:
                print("Age is odd.")               
    except ValueError:
        print("Invalid input! Please enter a whole number.")
check_age()