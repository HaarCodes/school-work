# Task 1 - Count 1 to 12
for a in range(1, 13): # ----------------------------------------------------------------------a is the container holding the content and range of 1-13
    print(a) # --------------------------------------------------------------------------------print the content of a in a list

    
print () # ------------------------------------------------------------------------------------adding space for next task


# Task 2 - Sum 1..200 (accumulator, while)
total_sum = 0 # -------------------------------------------------------------------------------starting amount
current_number = 1 # --------------------------------------------------------------------------number you start with 

while current_number <= 200: # ----------------------------------------------------------------sets the max number guideline
    total_sum += current_number # -------------------------------------------------------------Loop that adds the current number to the current total and changes the total base
    current_number += 1 # ---------------------------------------------------------------------Counting the increments by 1
    
print(f"Sum 1..200 = {total_sum}") # ----------------------------------------------------------print the following in text except for the total sum which is provided by the total_sum count function


print () # ------------------------------------------------------------------------------------adding space for next task


# Task 3 - Even numbers 0..30 (step sizes)
current_number = 1 # --------------------------------------------------------------------------number you start looking at
end_number = 30 # -----------------------------------------------------------------------------last number in sequence 

while current_number <= end_number: # ---------------------------------------------------------starts looping through numbers 
    if current_number % 2 == 0: # -------------------------------------------------------------boolean statement stating if the number can be divided by 2 with no remainder, if yes continue, if no the stop
        print(current_number, end=" ") # ------------------------------------------------------This prints them on the same line
        
    current_number += 1 # ---------------------------------------------------------------------If number is not divisible by 2 cleanly then this line moves you to the next number and does not add it to the list 


print() # -------------------------------------------------------------------------------------adding space for next task
print()


# Task 4 - Multiplication table (parameterized for)
k = int(input("Select a number between 1 and 10: ")) # ----------------------------------------sets up question and assigns the input from the user as an integer and k variable


multiplier = 1 # ------------------------------------------------------------------------------Starts the multiplier loop counter

while multiplier <= 10: # ---------------------------------------------------------------------creates the table up to value 10
    result = k * multiplier # -----------------------------------------------------------------assigns the result value of user input multiplied by multiplier
    print(f"{k} x {multiplier:2d} = {result}") # ----------------------------------------------prints the table 
    multiplier += 1 # -------------------------------------------------------------------------moves to the next number 

    
print() # -------------------------------------------------------------------------------------adding space for next task


# Task 5 - Read N numbers with validation (counted loop + guard)

# T5. Part 1: Ask how many numbers (N) and makes sure it's positive integer
while True: # ---------------------------------------------------------------------------------create infinite loop that repeats until it hits a break statement
    try:
        n = int(input("How many numbers do you want to enter? ")) # ---------------------------displays question, asks users for input, defines that input as n
        if n> 0: # ----------------------------------------------------------------------------checks to see if n is greater than 0
            break # ---------------------------------------------------------------------------if true then function stops
        else: # -------------------------------------------------------------------------------if false
            print("Invalid number, please try again.") # --------------------------------------function prints statement and tries the loop again
    except ValueError: # ----------------------------------------------------------------------if user does not input a valid integer
        print("Invalid input, please try again.") # -------------------------------------------function prints statement and tries the loop again

# T5. Part 2: Read N integers and add them up
total = 0 # -----------------------------------------------------------------------------------starting count at 0

for i in range (n): # -------------------------------------------------------------------------for all the index position in n, runs loop n number of times
    while True: # -----------------------------------------------------------------------------runs loop indefinitely until function hits a break 
        try: 
            num = int(input(f"Enter number {i + 1}: ")) # -------------------------------------asks user for next number starting with 1
            break # ---------------------------------------------------------------------------user inputs valid integer so function stops loop
        except ValueError: # ------------------------------------------------------------------input was not a whole number
            print("Invalid input, try again.") # ----------------------------------------------prints statement and starts the loop again
    total += num # ----------------------------------------------------------------------------adds valid numbers to the running total
    
# T5. Part 3: Sums and averages of N
average = total / n # -------------------------------------------------------------------------average calculation for n numbers 
print("Sum:", total) # ------------------------------------------------------------------------prints the sum 
print("Average:", average) # ------------------------------------------------------------------prints average 
        

print() # -------------------------------------------------------------------------------------adding space for next task


# Task 6 - Min/Max until "done" (sentinel loop, while)
smallest = None # -----------------------------------------------------------------------------setting baseline as empty when nothing has been entered yet
largest = None # ------------------------------------------------------------------------------setting baseline as empty when nothing has been entered yet

while True: # ---------------------------------------------------------------------------------infinite loop that repeats until hits a break statement
    entry = input("Enter an integer, when finished type 'Done':") # ---------------------------prompts user for number or done input
    
    if entry.lower() == "done": # -------------------------------------------------------------makes all letters in done lowercase to accept any version of done written by user
        break # -------------------------------------------------------------------------------user inputs done and loop finishes
        
    try:  
        number = int(entry) # -----------------------------------------------------------------turns input into integer
    except ValueError: # ----------------------------------------------------------------------user input is not number
        print("That's not an integer, try again.") # ------------------------------------------prints message
        continue # ----------------------------------------------------------------------------asks user for input again

    if smallest is None or number < smallest: # -----------------------------------------------checks if input number is the smallest of the numbers
        smallest = number # -------------------------------------------------------------------if yes, saves number as the new smallest number

    if largest is None or number > largest: # -------------------------------------------------checks if input number is the largest of the numbers
        largest = number # --------------------------------------------------------------------if yes, saves number as new largest number 


if smallest is None: # ------------------------------------------------------------------------once loop has ended, if user typed input done with no numbers entered
    print("No numbers were entered.") # -------------------------------------------------------print message
else: # ---------------------------------------------------------------------------------------if user inputed any number/s
    print("Smallest:", smallest) # ------------------------------------------------------------prints smallest number
    print("Largest:", largest) # --------------------------------------------------------------prints largest number 


print() # -------------------------------------------------------------------------------------adding space for next task 


# Task 7 - Count vowels in a word (looping over strings)
word = input("Enter word: ") # ----------------------------------------------------------------ask the user to type a word
vowels = "aeiou" # ----------------------------------------------------------------------------defines vowel/what is being lookied for in the input
count = 0 # -----------------------------------------------------------------------------------sets default start count at 0

for letter in word.lower(): # -----------------------------------------------------------------turn all letters in word lowercase then begins checking each letter
    if letter in vowels: # --------------------------------------------------------------------checks if letter is a vowel
        count = count + 1 # -------------------------------------------------------------------if it's a vowel then adds 1 to the count

print("The word", word, "has", count, "vowels.") # --------------------------------------------prints result


print() # -------------------------------------------------------------------------------------adding space for next task


# Task 8 - Simple stats from a list (looping over lists)
data = [12, 3, 7, 7, 20, -2, 0, 15, 15, 9] # --------------------------------------------------the list of numbers provided

count = 0 # -----------------------------------------------------------------------------------starts default count at 0
total = 0 # -----------------------------------------------------------------------------------running sum of number starting at 0
smallest = None # -----------------------------------------------------------------------------defaults smallest number starts at None when no numbers inputed
largest = None # ------------------------------------------------------------------------------defaults largest number starts at None when no numbers inputed 

for number in data: # -------------------------------------------------------------------------goes through list of numbers one at a time
    count = count + 1 # -----------------------------------------------------------------------keeping track of which numbers it has looked at in the list
    total = total + number # ------------------------------------------------------------------add each number to the count to find total

    if smallest is None or number < smallest: # -----------------------------------------------looks at which number is the smallest
        smallest = number # -------------------------------------------------------------------designate the smallest number

    if largest is None or number > largest: # -------------------------------------------------compares which number is the larget
        largest = number # --------------------------------------------------------------------designates the largest number 

# ---------------------------------------------------------------------------------------------once done running then:
print("Data:", data) 
print("Count:", count) # ----------------------------------------------------------------------prints how many numbers are in the list
print("Sum:", total) # ------------------------------------------------------------------------prints the total sum of the numbers
print("Min:", smallest) # ---------------------------------------------------------------------prints the smallest number
print("Max:", largest) # ----------------------------------------------------------------------prints the largest number 


print() # -------------------------------------------------------------------------------------adding space for next task


# Task 9 - Number guess (bounded attemps, while)

secret = 17 # ---------------------------------------------------------------------------------secret number is 17
max_attempts = 5 # ----------------------------------------------------------------------------guess attempts allowed

play_again = "yes" # --------------------------------------------------------------------------set yes so game can play at least once through

while play_again == "yes": # ------------------------------------------------------------------sets outer loop as one full game
    attempts = 0 # ----------------------------------------------------------------------------every game starts with 0 attempts made
    guessed = False # -------------------------------------------------------------------------becomes True if user guesses right

    while attempts < max_attempts: # ----------------------------------------------------------sets inner loop as number of attempts made until user runs out or guesses right
        guess_text = input("Guess the number (attempt " + str(attempts + 1) + " of 5): ") # ---ask user to guess

        try:  
            guess = int(guess_text) # ---------------------------------------------------------turns text into integer
        except ValueError: # ------------------------------------------------------------------runs error if guess is not a valid integer
            print("Whoops, that's not a number! Try again.") # --------------------------------prints message
            continue # ------------------------------------------------------------------------ask again without using up an attempt

        attempts = attempts + 1 # -------------------------------------------------------------counting up number of guesses user makes

        if guess < secret: # ------------------------------------------------------------------guess is below the secret number
            print("Too low") # ----------------------------------------------------------------prints too low
        else: 
            if guess > secret: # --------------------------------------------------------------the guess is above the secret number
                print("Too high") # -----------------------------------------------------------prints too high
            else: # ---------------------------------------------------------------------------if guess is not too low and not too high then it must be right
                print("Correct!") # -----------------------------------------------------------print correct
                guessed = True # --------------------------------------------------------------store user has won information
                break # -----------------------------------------------------------------------leave inner loop 

# ---------------------------------------------------------------------------------------------this runs after the inner loop ends (either from a win or running out of tries)
    if not guessed: # -------------------------------------------------------------------------user used all attempts without guessing correctly
        print("Shoot! Out of tries.") # -------------------------------------------------------reveal the secret number

    play_again = input("Play again? (yes/no): ").lower() # ------------------------------------asks user if they want to play again, converts any caps to lowercase to accept input

print("Until next time, make it so number one.") 


print() # -------------------------------------------------------------------------------------adding space for next task


# Task 10 - Tiny ASCII rectangle (nested loops)
width = int(input("Enter width: ")) # ---------------------------------------------------------ask user for width and converts to integer
height = int(input("Enter height: ")) # -------------------------------------------------------ask user for height and converts to integer

for row in range(height): # -------------------------------------------------------------------outer loops goes through each row
    for col in range(width): # ----------------------------------------------------------------inner loop goes through each spot in row
        if row == 0 or row == height - 1 or col == 0 or col == width - 1: # -------------------assesses if spot is on edge
            print("#", end="") # --------------------------------------------------------------if spot is on edge prints a # and stay on the same line
        else: # -------------------------------------------------------------------------------if not on edge
            print(" ", end="") # --------------------------------------------------------------prints space
    print() # ---------------------------------------------------------------------------------moves to next line when row is finished