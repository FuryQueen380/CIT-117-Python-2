# import AVR_Numerology as Num

# Globally assigned constants used only during object instantiation
BIRTH_NAME_NUMBERS = {'a':1, 'b':2, 'c':3, 'd':4, 'e':5, 'f':6, 'g':7, 'h':8, 'i':9, 'j':10, 'k':11, 'l':12, 'm':13,
                      'n':14, 'o':15, 'p':16, 'q':17, 'r':18, 's':19, 't':20, 'u':21, 'v':22, 'w':23, 'x':24, 'y':25, 'z':26}
VOWELS_KEY = "aoeui"

class Numerology:
    def __init__(self, sName:str, sDOB:str):
        # Assigns passed-in data to internal variables
        self.__sNameInAVR = sName
        self.__sDobInAVR = sDOB
        # Processes data as entered to be usable by program
        # Program needs vowels and consonants separated, but not full name
        self.__sVowsAVR = ""
        self.__sConsAVR = ""
        for i in self.__sNameInAVR.lower():
            if i.isalpha():
                if VOWELS_KEY.find(i) != -1:
                    self.__sVowsAVR += i
                else: self.__sConsAVR += i
        self.__sDobAVR = self.__sDobInAVR.replace('/', '').replace('-', '')
        # Calculates Numerology values from processed data
        self.__iLifePathAVR = self.__reduceNumbers(self.__sDobAVR)                              # Full Birth Date
        self.__iBirthDayAVR = self.__reduceNumbers(self.__sDobAVR[2:4])                         # Day of Birth Date
        self.__iAttitudeAVR = self.__reduceNumbers(self.__sDobAVR[0:4])                         # Month+Day of Birth Date
        self.__iSoulAVR = self.__reduceNumbers(self.__numberTranslation(self.__sVowsAVR))       # Vowels calculation
        self.__iPersAVR = self.__reduceNumbers(self.__numberTranslation(self.__sConsAVR))       # Consonant calculation
        self.__iPowerNameAVR = self.__reduceNumbers(str(self.__iSoulAVR + self.__iPersAVR))     # Sum of previous two values
        # FOR TESTING - Prints Internal variables not typically printed by program
        # self.__variablePrintChecks()

    # Background Math
    def __numberTranslation(self, sInputAVR:str) -> str :
        sTransAVR = ''
        for i in sInputAVR:
            sTransAVR+=str(BIRTH_NAME_NUMBERS.get(i,''))
        return sTransAVR
    # Prof. C has a MUCH cleaner one, but I can't make heads or tails of how it works lol
    # ^ I think I got how it worked, but I don't think it uses stuff we covered, and I don't fully understand it

    # I still kind of don't trust it, but I tested it against a number of 15-digit numbers and it seemed to work
    def __reduceNumbers(self, sNumber:str) -> int:
        iNumber = int(sNumber)
        while len(str(iNumber)) > 1:
            iNumber = (iNumber % 10) + (iNumber // 10)
        return iNumber

    @property
    def LifePathDescription(self) -> str :
        match self.LifePath:
            case 1: return "The Independent: Wants to work/think for themselves"
            case 2: return "The Mediator: Avoids conflict and wants love and harmony"
            case 3: return "The Performer: Likes music, art, and to perform or get attention"
            case 4: return "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful"
            case 5: return "The Adventurer: Likes to travel and meet others, often an extrovert"
            case 6: return "The Inner Child: Is meant to be a parent and/or one that is young at heart"
            case 7: return "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality"
            case 8: return "The Executive: Gravitates to money and power"
            case 9: return "The Humanitarian: Helps others and/or experiences pain and learns the hard way"


    # GETTERS
    # Retrieve core data - basically unused, but good to have for inheritance, I guess
    @property
    def Name(self) -> str : return self.__sNameInAVR
    @property
    def Birthdate(self) -> str : return self.__sDobInAVR
    # Numbers from birthday
    @property
    def LifePath(self) -> int : return self.__iLifePathAVR
    @property
    def BirthDay(self) -> int : return self.__iBirthDayAVR
    @property
    def Attitude(self) -> int : return self.__iAttitudeAVR
    # Numbers from name
    @property
    def Soul(self) -> int : return self.__iSoulAVR
    @property
    def Personality(self) -> int : return self.__iPersAVR
    @property
    def PowerName(self) -> int : return self.__iPowerNameAVR


    def __variablePrintChecks(self):
        print("__sNameInAVR: ",self.__sNameInAVR)
        print("__sDobInAVR: ",self.__sDobInAVR)
        print("__sDobAVR: ",self.__sDobAVR)
        print("__sVowsAVR: ",self.__sVowsAVR)
        print("__sConsAVR: ",self.__sConsAVR)