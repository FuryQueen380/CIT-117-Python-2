# Name:         Alexis Rich
# Assignment:   Real Estate and Files
# Reflection:   What did I like? - I liked worked with the csv.reader
#               What did I struggle with? - I struggled with getting the median to work right, and diagnosing where the problem was
#               Which import method was used? - I'm not really sure how to answer this, to be honest
#               How many dictionaries were used? - 985 houses + 2 in output + 3 for stats = 990 dictionaries (you thought you'd get me with this one, huh?)
#               What two things did I learn?
#                   1. I need to give myself *SIGNIFICANTLY* more time.  Doing this so close to deadline *sucked*
#                   2. Dictionaries aren't always the answer.  listHousesAVR used to be a dictionary with the addresses
#                       for the keys, then TK pointed out the median was not correct, which is when I realized I was
#                       losing four entries because the same address was in the report multiple times.

# The docks
import csv

# Global variable declarations

# String Constants
FILE_PATH = 'RealEstateData.csv'
STR_GREETING = f"\n\nHello, BDJ Real Estate\n\nHere are your company-wide sales statistics:"
PROMPT_DATA_SORT = "Would you like to see sorted data?"

# Core code

def getDataInput() -> list :
    listHousesAVR = []
    with open(FILE_PATH, 'r') as fileInputAVR:
        reader = csv.reader(fileInputAVR)
        next(reader)  # Skips header
        for row in reader:
            listHousesAVR.append({"City":row[1].title(),
                                  "State":row[3],
                                  "Zip":int(row[2]),
                                  "Type":row[7].title(),
                                  "Price":float(row[8])})
    return listHousesAVR

def getMedian(iPricesAVR: list) -> float :
    iPricesAVR.sort()
    iMedianAVR = len(iPricesAVR) // 2  # The half is always going to happen, so this can be outside the if
    if len(iPricesAVR) % 2 != 0: return iPricesAVR[iMedianAVR]
    else: return (iPricesAVR[iMedianAVR] + iPricesAVR[iMedianAVR - 1]) / 2

def output(dictToPrintAVR: dict):
    # The sort option wasn't requested, but I really wanted to try it:
    sInputAVR = input(PROMPT_DATA_SORT+" (k: key, v: value, _: no)")
    match sInputAVR:
        case "k":dictOutputAVR = dict(sorted(dictToPrintAVR.items()))
        case "v":dictOutputAVR = dict(sorted(dictToPrintAVR.items(), key=lambda item: item[1], reverse=True))
        case _: dictOutputAVR = dict(dictToPrintAVR.items())
    # What's actually necessary for the print-out:
    for key, value in dictOutputAVR.items():
        print(f"{key:<20} {value:15,.2f}")

def main():
    # Container declarations
    lPricesAVR = []
    dictCitySumAVR = {}
    dictZipSumAVR = {}
    dictTypeSumAVR = {}
    fTotalPriceAVR = 0.0

    listHousesAVR = getDataInput()

    for value in listHousesAVR:
        # Extract City, Type, Zip, Price - I did this in the getDataInput function  Oops
        lPricesAVR.append(value["Price"])
        fTotalPriceAVR += value["Price"]

        # Create dictionary to total by City
        if dictCitySumAVR.get(value["City"]):dictCitySumAVR[value["City"]] += value["Price"]
        else:dictCitySumAVR[value["City"]] = value["Price"]

        # Create dictionary to total by Zip
        if dictZipSumAVR.get(value["Zip"]): dictZipSumAVR[value["Zip"]] += value["Price"]
        else: dictZipSumAVR[value["Zip"]] = value["Price"]

        # Create dictionary to total by Type
        if dictTypeSumAVR.get(value["Type"]): dictTypeSumAVR[value["Type"]] += value["Price"]
        else: dictTypeSumAVR[value["Type"]] = value["Price"]
        # ^ These could maybe be made a function? - No.  No, I don't think so.
    lPricesAVR.sort()

    print(STR_GREETING)
    print(f"Minimum:             {lPricesAVR[0]:15,.2f}")
    print(f"Maximum:             {lPricesAVR[-1]:15,.2f}")
    print(f"Total:               {fTotalPriceAVR:15,.2f}")
    print(f"Average:             {fTotalPriceAVR/len(lPricesAVR):15,.2f}")
    print(f"Median:              {getMedian(lPricesAVR):15,.2f}")

    # This could be wrapped in a Whiler with another match-case for interactivity,
    # but I don't think I left myself enough time to integrate that correctly
    print(f"\nSummary by City:")
    output(dictCitySumAVR)
    print(f"\nSummary by Zip:")
    output(dictZipSumAVR)
    print(f"\nSummary by Property Type:")
    output(dictTypeSumAVR)

main()