import random
## imports the random module to generate a random value used later in the code

print()
print("Welcome to the Random Name Generator 2000!")
print("Created by Brian and Kevin")
print("\n")
## prints the welcome message for the user

first = ["Gabe", "Street", "Tommy", "Bron", "Willie", "Rose", "Vampire", "Aubrey",
         "Luna", "Collister", "Hippopotamus", "White-Hair", "Snake-Zero-Zero", "Tim",
         "Vicky", "Smallmeat", "Oiled", "Greasy", "Pippy", "Moonwalker", "Dj", "Large-Man",
         "Small-fry", "Cheesball", "Ugly", "Dr.", "Hugh", "Snake-Man"]

last = ['Currypowder', 'Pepsi', 'Bartholemule', 'Tomatoboy', 'Johnson', 'Wesson', 'Pitbull', 'Kool-aid', 'Batman',
        'Joker', 'Bigmeat', 'Brady', 'Small', 'Dumpling', 'Toothpick', 'Shortcake', 'Frylock', 'Meatwad', 'Mastershake',
        'Carl', 'Pepperjack', 'Burgler', 'Fortnite', 'Bum', 'Ahh', 'Doodle', 'Noodle', 'McGee', 'Loser', 'Gigabyte']

suffix = ['II', 'III', 'IV', 'V', 'Jr.']
## these are the list of names that the program will randomly choose from

def print_nice_box(text):
    length = len(text) + 4
    print('⌜' + '-' * length + '⌝')
    print('|  ' + text + '  |')
    print('⌞' + '-' * length + '⌟')
    print()
## this is a function that prints a nice box around the generated names to help with readability

while True:
    userinput = input("Type 'Enter' to generate a random name! or type 'add' to add a name, or type 'q' to quit. \n").strip().lower()
# This part of the while loops asks for the user to input their choice.
# The program continues based on the user's input.
    
    if userinput == 'q':
        break
# If the user types 'q', the program will exit the loop and end the program.

    if userinput == "add":
        list_choose = input("Would you like to add a first name, last name or suffix? (f/l/s): ").strip().lower()
        if list_choose.lower() == 'f':
            new_first = input("Enter the name you would like to add: ")
            if new_first:
                first.append(new_first)
        elif list_choose.lower() == 'l':
            new_last = input("Enter the name you would like to add: ")
            if new_last:
                last.append(new_last)
        elif list_choose.lower() == 's':
            new_suffix = input("Enter the suffix you would like to add: ")
            if new_suffix:
                suffix.append(new_suffix)
        print("Name added successfully!\n")
        continue
# Based on user input, the user can add a new name to the respective list.
    
    f = random.choice(first)
    l = random.choice(last)
    if random.randint(0, 10) > 4:
        fullName = f + " " + l + " " + random.choice(suffix)
    else:
        fullName = f + " " + l
    # This part generates a random name by choosing a first and last name from the lists.
    # There is a random number that generates between 0 and 10, and if it is greater than 4,
    # it adds a suffix to the name.

    print_nice_box(fullName)
    # This is the print function that prints the generated name and a the box around it.
