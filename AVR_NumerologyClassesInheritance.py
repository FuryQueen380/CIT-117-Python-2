# Name: Alexis Rich
# Assignment: Numerology Classes
# Reflection:   What did you like?
#                   I liked being able to bounce off the assignment as needed because I gave myself as much time as I did
#               What did you struggle with?
#                   I feel I struggled most with figuring out the best way to process the data
#               How could you redo a previous assignment with classes?
#                   Interplanetary weights could be redone to use objects instead of dictionaries, allowing us to track more people, or track over time
#               Share exactly 2 things you learned on this assignment:
#                   1.  Calculation during instantiation is preferred wherever possible
#                   2.  Most code used in procedural programming can be encapsulated in an object, reducing the size of the main program considerably

# The docks
import AVR_NumerologyLifePathDetails

# String Constant Literals

# Global Variable Declaration
CALENDAR = {"01":31, "02":28, "03":31, "04":30, "05":31, "06":30, "07":31, "08":31, "09":30, "10":31, "11":30, "12":31}


# Declare Main()
def main():
    while True:
        sNameInAVR = input("\nClient Name: ").strip().title()
        if not sNameInAVR: break    # Ends program on no name submission
        while(True):
            sDobInAVR = input("Client DoB(mm/dd/yyyy): ")
            if sDobInAVR.replace("/", "").replace("-", "").isdigit() and len(sDobInAVR) == 10:
                # There's probably a better way to do reactive date validation than a dictionary, but this works well enough
                if 1 <= int(sDobInAVR[3:5]) <= CALENDAR.get(sDobInAVR[0:2],0): break
            print("Invalid input. Please try again.")
        testClientAVR = AVR_NumerologyLifePathDetails.Numerology(sNameInAVR, sDobInAVR)

        print()
        print(f"Life Path #:    {testClientAVR.LifePath} - {testClientAVR.LifePathDescription}")
        print(f"Birthday #:     {testClientAVR.BirthDay}")
        print(f"Attitude #:     {testClientAVR.Attitude}")
        print(f"Soul #:         {testClientAVR.Soul}")
        print(f"Personality #:  {testClientAVR.Personality}")
        print(f"Power #:        {testClientAVR.PowerName}")

        # We could do a "Save client?" thing here, but that's out-of-scope, I think

# Call Main()
main()