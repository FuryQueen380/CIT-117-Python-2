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


    # GETTERS
    # Retrieve core data - basically unused, but good to have for inheritance, I guess
    def getName(self) -> str : return self.__sNameInAVR
    def getBirthdate(self) -> str : return self.__sDobInAVR
    # Numbers from birthday
    def getLifePath(self) -> int : return self.__iLifePathAVR
    def getBirthDay(self) -> int : return self.__iBirthDayAVR
    def getAttitude(self) -> int : return self.__iAttitudeAVR
    # Numbers from name
    def getSoul(self) -> int : return self.__iSoulAVR
    def getPersonality(self) -> int : return self.__iPersAVR
    def getPowerName(self) -> int : return self.__iPowerNameAVR


    def __variablePrintChecks(self):
        print("__sNameInAVR: ",self.__sNameInAVR)
        print("__sDobInAVR: ",self.__sDobInAVR)
        print("__sDobAVR: ",self.__sDobAVR)
        print("__sVowsAVR: ",self.__sVowsAVR)
        print("__sConsAVR: ",self.__sConsAVR)