import random
from api_von_wikipedia import Wikitext

def show_menu():
    print("Menue")
    print("1 - Eine Geschichte erstellen")
    print("2 - Starte das Ratespiel")
    eingabe = input("Bitte wählen Sie eine Option aus: ")
    return eingabe

def main():
    print("Herzlich Willkomen bei Schmarnpedia")
    eingabe = show_menu()
    if eingabe == "1":
        print(modus_geschichte1())
    if eingabe == "2":
        print("Modus Ratespiel")

def welcome():
    print("Herzlich Willkomen bei Schmarnpedia")

def modus_geschichte1():
    print("Modus Geschichte 1")
    return Wikitext





# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
