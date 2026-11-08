#------------------------------------------------------------------------------------------Task 1 - Count 1 to 12
for a in range(1, 13):                                                                     # a is the container holding the content and range of 1-13
    print(a)                                                                               # Print the content of a in a list
print ()                                                                                   # Adding space for next task


#------------------------------------------------------------------------------------------Task 2 - Sum 1..200 (accumulator, while)
total_sum = 0                                                                              # Starting amount
current_number = 1                                                                         # Number you start with 

while current_number <= 200:                                                               # Sets the max number guideline
    total_sum += current_number                                                            # Loop that adds the current number to the current total and changes the total base
    current_number += 1                                                                    # Counting the increments by 1
    
print(f"Sum 1..200 = {total_sum}")                                                         # Print the following in text except for the total sum which is provided by the total_sum count function
print ()                                                                                   # Adding space for next task


#------------------------------------------------------------------------------------------Task 3 - Even numbers 0..30 (step sizes)
current_number = 1                                                                         # Number you start looking at
end_number = 30                                                                            # Last number in sequence 

while current_number <= end_number:                                                        # Starts looping through numbers 
    if current_number % 2 == 0:                                                            # Boolean statement stating if the number can be divided by 2 with no remainder, if yes continue, if no the stop
        print(current_number, end=" ")                                                     # This prints them on the same line
        
    current_number += 1                                                                    # If number is not divisible by 2 cleanly then this line moves you to the next number and does not add it to the list 
print()                                                                                    # Adding space for next task



#------------------------------------------------------------------------------------------Task 4 - Multiplication table (parameterized for)
k = int(input("Select a number between 1 and 10: "))                                       # Sets up question and assigns the input from the user as an integer and k variable


multiplier = 1                                                                             # Starts the multiplier loop counter

while multiplier <= 10:                                                                    # Creates the table up to value 10
    result = k * multiplier                                                                # Assigns the result value of user input multiplied by multiplier
    print(f"{k} x {multiplier:2d} = {result}")                                             # Prints the table 
    multiplier += 1                                                                        # Moves to the next number 
print()                                                                                    # Adding space for next task                                                                                   


#------------------------------------------------------------------------------------------Task 5 - Read N numbers with validation (counted loop + guard)

# T5. Part 1: Ask how many numbers (N) and makes sure it's positive integer
while True:                                                                                # Create infinite loop that repeats until it hits a break statement
    try:
        n = int(input("How many numbers do you want to enter? "))                          # Displays question, asks users for input, defines that input as n
        if n> 0:                                                                           # Checks to see if n is greater than 0
            break                                                                          # If true then function stops
        else:                                                                              # If false
            print("Invalid number, please try again.")                                     # Function prints statement and tries the loop again
    except ValueError:                                                                     # If user does not input a valid integer
        print("Invalid input, please try again.")                                          # Function prints statement and tries the loop again

# T5. Part 2: Read N integers and add them up
total = 0                                                                                  # Starting count at 0

for i in range (n):                                                                        # For all the index position in n, runs loop n number of times
    while True:                                                                            # Runs loop indefinitely until function hits a break 
        try: 
            num = int(input(f"Enter number {i + 1}: "))                                    # Asks user for next number starting with 1
            break                                                                          # User inputs valid integer so function stops loop
        except ValueError:                                                                 # Input was not a whole number
            print("Invalid input, try again.")                                             # Prints statement and starts the loop again
    total += num                                                                           # Adds valid numbers to the running total
    
# T5. Part 3: Sums and averages of N
average = total / n                                                                        # Average calculation for n numbers 
print("Sum:", total)                                                                       # Prints the sum 
print("Average:", average)                                                                 # Prints average 
print()                                                                                    # Adding space for next task                                                                                  


#------------------------------------------------------------------------------------------Task 6 - Min/Max until "done" (sentinel loop, while)
smallest = None                                                                            # Setting baseline as empty when nothing has been entered yet
largest = None                                                                             # Setting baseline as empty when nothing has been entered yet

while True:                                                                                # Infinite loop that repeats until hits a break statement
    entry = input("Enter an integer, when finished type 'Done':")                          # Prompts user for number or done input
    
    if entry.lower() == "done":                                                            # Makes all letters in done lowercase to accept any version of done written by user
        break                                                                              # User inputs done and loop finishes
        
    try:  
        number = int(entry)                                                                # Turns input into integer
    except ValueError:                                                                     # User input is not number
        print("That's not an integer, try again.")                                         # Prints message
        continue                                                                           # Asks user for input again

    if smallest is None or number < smallest:                                              # Checks if input number is the smallest of the numbers
        smallest = number                                                                  # If yes, saves number as the new smallest number

    if largest is None or number > largest:                                                # Checks if input number is the largest of the numbers
        largest = number                                                                   # If yes, saves number as new largest number 


if smallest is None:                                                                       # Once loop has ended, if user typed input done with no numbers entered
    print("No numbers were entered.")                                                      # Print message
else:                                                                                      # If user inputed any number/s
    print("Smallest:", smallest)                                                           # Prints smallest number
    print("Largest:", largest)                                                             # Prints largest number 
print()                                                                                    # Adding space for next task                                                                                    


#------------------------------------------------------------------------------------------Task 7 - Count vowels in a word (looping over strings)
word = input("Enter word: ")                                                               # Ask the user to type a word
vowels = "aeiou"                                                                           # Defines vowel/what is being lookied for in the input
count = 0                                                                                  # Sets default start count at 0

for letter in word.lower():                                                                # Turn all letters in word lowercase then begins checking each letter
    if letter in vowels:                                                                   # Checks if letter is a vowel
        count = count + 1                                                                  # If it's a vowel then adds 1 to the count

print("The word", word, "has", count, "vowels.")                                           # Prints result
print()                                                                                    # Adding space for next task                                                                                   


#------------------------------------------------------------------------------------------Task 8 - Simple stats from a list (looping over lists)
data = [12, 3, 7, 7, 20, -2, 0, 15, 15, 9]                                                 # The list of numbers provided

count = 0                                                                                  # Starts default count at 0
total = 0                                                                                  # Running sum of number starting at 0
smallest = None                                                                            # Defaults smallest number starts at None when no numbers inputed
largest = None                                                                             # Defaults largest number starts at None when no numbers inputed 

for number in data:                                                                        # Goes through list of numbers one at a time
    count = count + 1                                                                      # Keeping track of which numbers it has looked at in the list
    total = total + number                                                                 # Add each number to the count to find total

    if smallest is None or number < smallest:                                              # Looks at which number is the smallest
        smallest = number                                                                  # Designate the smallest number

    if largest is None or number > largest:                                                # Compares which number is the larget
        largest = number                                                                   # Designates the largest number 

# once done running then:
print("Data:", data) 
print("Count:", count)                                                                     # Prints how many numbers are in the list
print("Sum:", total)                                                                       # Prints the total sum of the numbers
print("Min:", smallest)                                                                    # Prints the smallest number
print("Max:", largest)                                                                     # Prints the largest number 
print()                                                                                    # Adding space for next task                                                                                    


#------------------------------------------------------------------------------------------Task 9 - Number guess (bounded attemps, while)
secret = 17                                                                                # Secret number is 17
max_attempts = 5                                                                           # Guess attempts allowed

play_again = "yes"                                                                         # Set yes so game can play at least once through

while play_again == "yes":                                                                 # Sets outer loop as one full game
    attempts = 0                                                                           # Every game starts with 0 attempts made
    guessed = False                                                                        # Becomes True if user guesses right

    while attempts < max_attempts:                                                         # Sets inner loop as number of attempts made until user runs out or guesses right
        guess_text = input("Guess the number (attempt " + str(attempts + 1) + " of 5): ")  # Ask user to guess

        try:  
            guess = int(guess_text)                                                        # Turns text into integer
        except ValueError:                                                                 # Runs error if guess is not a valid integer
            print("Whoops, that's not a number! Try again.")                               # Prints message
            continue                                                                       # Ask again without using up an attempt

        attempts = attempts + 1                                                            # Counting up number of guesses user makes

        if guess < secret:                                                                 # Guess is below the secret number
            print("Too low")                                                               # Prints too low
        else: 
            if guess > secret:                                                             # The guess is above the secret number
                print("Too high")                                                          # Prints too high
            else:                                                                          # If guess is not too low and not too high then it must be right
                print("Correct!")                                                          # Print correct
                guessed = True                                                             # Store user has won information
                break                                                                      # Leave inner loop 

# this runs after the inner loop ends (either from a win or running out of tries)
    if not guessed:                                                                        # User used all attempts without guessing correctly
        print("Shoot! Out of tries.")                                                      # Reveal the secret number

    play_again = input("Play again? (yes/no): ").lower()                                   # Asks user if they want to play again, converts any caps to lowercase to accept input

print("Until next time, make it so number one.")                                           # Prints farewell message 
print()                                                                                    # Adding space for next task                                                                                    


#------------------------------------------------------------------------------------------Task 10 - Tiny ASCII rectangle (nested loops)
width = int(input("Enter width: "))                                                        # Ask user for width and converts to integer
height = int(input("Enter height: "))                                                      # Ask user for height and converts to integer

for row in range(height):                                                                  # Outer loops goes through each row
    for col in range(width):                                                               # Inner loop goes through each spot in row
        if row == 0 or row == height - 1 or col == 0 or col == width - 1:                  # Assesses if spot is on edge
            print("#", end="")                                                             # If spot is on edge prints a # and stay on the same line
        else:                                                                              # If not on edge
            print(" ", end="")                                                             # Prints space
    print()                                                                                # Moves to next line when row is finished 