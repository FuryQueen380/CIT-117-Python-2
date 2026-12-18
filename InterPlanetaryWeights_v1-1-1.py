# Name:         Alexis Rich
# Assignment:   Planetary Weights Dictionaries
# Reflections:  What did I like?            - I really liked practicing with try/excepts and figuring out specifically global dictionaries
#               What did I struggle with?   - Between figuring it out and not finding artifacts that disrupted its usage, I had a really hard time with global dictionary declaration and usage
#               Share exactly 2 things I learned on this assignment:
#               1.) Once again, declaring global dictionaries
#               2.) f-strings can allocate space for strings without needing the format() function.  I don't think I ever did it before

# I wonder if PyCharm auto generates a change log, or if I need to practice my documentation lol

# The docks
import pickle

# Global variable declaration
STR_HEADER = "here are your weights on our Solar System's planets."
PROMPT_HISTORY = "Would you like to see history?(y/N): "
ERR_NO_HISTORY = "History database either empty or nonexistent."
PROMPT_NAME = "Please enter your name(enter blank to quit): "
ERR_NAME_IN_HISTORY = "Name already exists in database; please enter another name."
PROMPT_WEIGHT = "Please enter your weight in lbs: "
ERR_PROMPT_WEIGHT_NaN = "Not a Number.  Please enter your weight in lbs: "
dictPlanetFactors = {"Mercury": 0.38,
                     "Venus": 0.91,
                     "our Moon": 0.165,
                     "Jupiter": 2.34,
                     "Saturn": 0.93,
                     "Uranus": 0.92,
                     "Neptune": 1.12,
                     "Pluto": 0.066}

# Let's start with the function to read the file
def FileRead():
    try:
        with open('arPlanetaryWeights.db', 'rb') as fInputFileAVR:
            return pickle.load(fInputFileAVR)
    except FileNotFoundError:
        dictPlanetHistory = {}
        return dictPlanetHistory

# Now to write to the file
def FileWrite(dictPlanetHistory):
    with open('arPlanetaryWeights.db', 'wb') as fOutputFileAVR:
        pickle.dump(dictPlanetHistory, fOutputFileAVR)              # Binary amend *might* be more efficient, but skips an explicitly demanded step

# Now for a math method
def Math(fEarthWeightAVR):
    dictPersonWeights = {}                                          # Instantiates Person Weights dictionary
    for key, value in dictPlanetFactors.items():
        dictPersonWeights[key] = value * fEarthWeightAVR
    return dictPersonWeights

# Let's get a function in here to print the dictionary data
def Output(sNameAVR, dictPersonWeights):
    print(f"{sNameAVR}, {STR_HEADER}")
    for key, value in dictPersonWeights.items():
        print(f"Weight on {key+':':9s} {value:10,.2f}")

# Main function time!
def Main():
    dictPlanetHistory = FileRead()
    sPrintHistAVR = input(PROMPT_HISTORY).strip().lower()
    if sPrintHistAVR.startswith('y'):                               # Checks for an affirmative response; assumes negative
        if not dictPlanetHistory: print(ERR_NO_HISTORY)
        else:
            for key, value in dictPlanetHistory.items(): Output(key, value)     # Loops the output call for every person in history
    while True:                                                                 # Loop to prompt for a unique name
        sNameAVR = input(PROMPT_NAME).strip().title()
        if sNameAVR == '': break                                                # Breaks loop if entry is empty; if not sNameAVR should work, but I'm not stealing TK's work
        if dictPlanetHistory.get(sNameAVR):                                     # Checks if dictionary has name already
            print(ERR_NAME_IN_HISTORY)
            continue                                                            # Resets loop if name is present
        sEarthWeightAVR = input(PROMPT_WEIGHT).strip()
        while True:
            try:
                fEarthWeightAVR = float(sEarthWeightAVR)
                break
            except ValueError:
                sEarthWeightAVR = input(ERR_PROMPT_WEIGHT_NaN).strip()
        dictPersonWeights = Math(fEarthWeightAVR)                                                       # Calls Math() to create and populate a local person weight dictionary
        Output(sNameAVR, dictPersonWeights)                                                             # Prints current dictionary
        dictPlanetHistory[sNameAVR] = dictPersonWeights                                                 # Adds current dictionary to history dictionary
    FileWrite(dictPlanetHistory)                                                                        # Writes file

# Main call
Main()