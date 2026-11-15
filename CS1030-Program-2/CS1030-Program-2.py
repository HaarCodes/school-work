while True:
    print("Please enter amount of change (1-99) or 0 to exit")
    print()

    change = int(input()) 

    if change == 0: # sentinel value that exits the loop and ends program
        break

    quarters = 0
    dimes = 0
    nickels = 0 
    pennies = 0

    while change >= 25: 
        change = change - 25
        quarters = quarters + 1

    while change >= 10: 
        change = change - 10
        dimes = dimes + 1

    while change >= 5:
        change = change - 5
        nickels = nickels + 1

    pennies = change 

    print()
    print("Quarters:", quarters)
    print("Dimes:", dimes)
    print("Nickelts:", nickels)
    print("pennies:", pennies)
    print()