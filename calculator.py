# match day:
#     case "Monday":
#         print("It's Monday!")
#     case "Tuesday":
#         print("It's Tuesday!")
#     case "Wednesday":
#         print("It's Wednesday!")
#     case "Thursday":
#         print("It's Thursday!")
#     case "Friday":
#         print("It's Friday!")
#     case "Saturday":
#         print("It's Saturday!")
#     case "Sunday":
#         print("It's Sunday!")
#     case _:
#         print("Invalid day")
        
#read string and length of a string
#s = input("Enter a string: ")
#print("Length of the string is:", len(s))

#memu drivenn calculator that run util user exits
while True:
    print("Menu:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    
    choice = input("Enter your choice (1-5): ")
    
    if choice == '5':
        print("Exiting the calculator. Goodbye!")
        break
    
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    
    match choice:
        case '1':
            print(f"The result is: {num1 + num2}")
        case '2':
            print(f"The result is: {num1 - num2}")
        case '3':
            print(f"The result is: {num1 * num2}")
        case '4':
            if num2 != 0:
                print(f"The result is: {num1 / num2}")
            else:
                print("Error: Division by zero is not allowed.")
        case _:
            print("Invalid choice. Please try again.")