'''
Name:           Alexis Rich
Assignment:     Password Validator with Ifs, Loops, Strings, and Lists
Reflections:    What did you like about the assignment?
                What did you struggle with?
                How did you prioritize efficiency & reduce REPETITION?
                Top 2 things learned from this assignment?
                1.) Global Variables don't work the way I thought they do, or maybe I'm doing it wrong
                2.) Boolean variables don't have to be set 1:1 to how we think of things to work efficiently
'''

'''
Rules:
1.) All variables shall be named like "v_AVR", and constants in all caps with a lowercase type prefix
2.) Prompt user for first & last name in one string, &  store in sNameAVR
3.) Use a loop to request for a password until a valid one is entered
4.) Prompt user for desired password & store in sPasswordAVR
5.) Extract initials from sNameAVR and store in sInitialsAVR
6.) Check for password requirements (as described in PasswordInput() function)
7.) If sPasswordAVR passes, output sVALID_PASSWORD, and break loop
8.) Main() is required, other functions are optional (lol)
9.) USE COMMENTS!!! (I hope this helps, lol)
10.) Include the header comment block (Well, would you look at that?  I already did that!)
'''

# The Docks (for imports, lol)

# Global variable and constant declarations
# Global variables - confirm that these need to be global
sNameAVR = ""       # Store 1 first name and 1 last name (maybe we can robust-ify it to handle other naming conventions)
sInitialsAVR = ""   # Stores the initials scraped from sNameAVR at input
sPasswordAVR = ""   # This will be iterated repeatedly until a valid password is entered

# Global Constants
sERR_LENGTH = "Password must be between 8 and 12 characters."
sERR_START = "Password can't start with 'Pass' or 'pass'."
sERR_UPPER = "Password must contain at least 1 capital letter."
sERR_LOWER = "Password must contain at least 1 lowercase letter."
sERR_NUMBER = "Password must contain at least 1 number."
sERR_SPECIAL = "Password must contain at least 1 of these characters: ! @ # $ % ^"
sERR_INITIALS = "Password cannot contain user's initials."
sERR_DUPLICATES = "Password cannot contain duplicate characters.\n\tThese characters appear more than once: "
sVALID_PASSWORD = "Password is valid and okay to use."

# Main definition
def Main():
    sInitialsAVR = NameInput()
    PasswordInput(sInitialsAVR)


# Name Validator
def NameInput():
    # Input loop
    while True:
        # Prompts for input
        sNameAVR = input("Please enter your first and last name: ").strip().title()
        # Checks if valid name: two names, no numbers(?)
        if sNameAVR.count(" ") == 1: break  # two names
        print("Invalid input. Please try again.")
    # Derives the initials from the entered name
    sNamePartsAVR = sNameAVR.partition(" ")
    sInitialsAVR = sNamePartsAVR[0][0] + sNamePartsAVR[2][0]

    # Confirms variables were entered correctly
    print("Entered name: ", sNameAVR)
    print("  Name parts: ", sNamePartsAVR)
    print("    Initials: ", sInitialsAVR)

    # Returns variable values
    return sInitialsAVR


# Password validator function
def PasswordInput(sInitialsAVR):
    '''
    Invoked to check for the following password requirements:
    1.) Length must be between 8 and 12 characters.
    2.) Can't start with 'Pass' or 'pass'.
    3.) Must contain at least one capital letter, one lowercase letter, one number, and one of [!, @, #, $, %, ^]
    4.) Can't contain the user's initials.
    5.) Can't contain duplicate characters, listing the characters
    '''
    # Input loop
    while True:
        # Re/set sentinel variables

        bLengthAVR = True,
        bStartAVR = True,
        bUpperAVR = True,
        bLowerAVR = True,
        bNumberAVR = True,
        bSpecialAVR = True,
        bInitialsAVR = True,
        bDuplicatesAVR = False
        sSpecialAVR = "!@#$%^"
        dCharCountAVR = {}

        # Prompts for input
        sPasswordAVR = input("\nPlease enter your desired password: ")

        # Check for validity
        if 8 <= len(sPasswordAVR) <= 12: bLengthAVR = False
        if not sPasswordAVR.lower().startswith("pass"): bStartAVR = False
        for sChar in sPasswordAVR:
            if sChar.isupper() : bUpperAVR = False
            if sChar.islower() : bLowerAVR = False
            if sChar.isdigit() : bNumberAVR = False
            if sSpecialAVR.find(sChar) != -1: bSpecialAVR = False
            if dCharCountAVR.get(sChar.lower(), -1) == -1 : dCharCountAVR[sChar.lower()] = 1
            else:
                dCharCountAVR[sChar.lower()] += 1
                bDuplicatesAVR = True
        if sPasswordAVR.upper().find(sInitialsAVR) == -1: bInitialsAVR = False

        bValidAVR = set([bLengthAVR, bStartAVR, bUpperAVR, bLowerAVR, bNumberAVR, bSpecialAVR, bDuplicatesAVR, bInitialsAVR])
        '''
        # Variable Confirmation
        print("  Password: ", sPasswordAVR)
        print("    Length: ", bLengthAVR)
        print("     Start: ", bStartAVR)
        print("     Upper: ", bUpperAVR)
        print("     Lower: ", bLowerAVR)
        print("    Number: ", bNumberAVR)
        print("   Special: ", bSpecialAVR)
        #  print("OtherChars: ", bOtherCharsAVR)
        print("  Initials: ", bInitialsAVR)
        print("Duplicates: ", bDuplicatesAVR)
        print("CharCounts:")
        print(dCharCountAVR)
        print(bValidAVR)
        '''
        # Output errors
        if bLengthAVR: print(sERR_LENGTH)
        if bStartAVR: print(sERR_START)
        if bUpperAVR: print(sERR_UPPER)
        if bLowerAVR: print(sERR_LOWER)
        if bNumberAVR: print(sERR_NUMBER)
        if bSpecialAVR: print(sERR_SPECIAL)
        if bInitialsAVR: print(sERR_INITIALS)
        if bDuplicatesAVR:
            print(sERR_DUPLICATES)
            for key, value in dCharCountAVR.items():
                if value > 1: print("\t", key, ": ", value, " times")

        # MWAHAHAHAHAHAHAHAHAHAHA
        # I FIGURED IT OUT!  AT LONG LAST!

        # Breaks loop if password is valid
        bValidAVR.remove(False)
        if not bValidAVR:
            print("\n", sVALID_PASSWORD)
            break


# Main invocation
Main()