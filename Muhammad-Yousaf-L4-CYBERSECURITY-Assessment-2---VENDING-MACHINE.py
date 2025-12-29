"""
Assessment 2 INTRO TO PROGRAMMING L4 
MUHAMMAD YOUSAF
VENDING MACHINE
"""
import pyttsx3

engine=pyttsx3.init()
engine.setProperty("rate", 150)

def speak (message):
    engine.say(message)
    engine.runAndWait()

items={
      "A1": ("Water",6.0),
      "A2": ("Juice",5.5),
      "B1": ("Chips",4.5),
      "B2": ("Chocolate",6.0),
      "C1": ("Cookies", 3.0),
      "C2": ("Milkshake",8.0),
      "D1": ("Sandwitch",10.50),
      }

def show_menu():
    print("\n====== MUHAMMAD YOUSAF VENDING MACHINE MENU ======")
    print("Code    Item         Price(AED)")
    print("------------------------------")
    for code, value in items.items():
        print(f"{code}  {value[0]:10}  {value[1]:.2f}")
        print("-------------------------------------")
        
def print_receipt(item, price, paid, change):
    print("\n---------- RECEIPT ----------")
    print(f"Item Purchased : {item}")
    print(f"Item Price     : {price:.2f} AED")
    print(f"Money Inserted : {paid:.2f} AED")
    print(f"Change         : {change:.2f} AED")
    print("Thank you. Please come again!")
    print("-----------------------------")

    
#Main program starts here 
show_menu()
speak("Welcome to Muhammad Yousaf vending machine. please select your item.")
code=input("Enter item code:").upper()

if code in items:
    item_name, item_price = items [code]
    speak(f"You selected {item_name}")
    
    money =float(input("Insert money:"))
    
    if money >= item_price:
        change = money - item_price
        
        print(f"\n {item_name} dispensed sucessfully.")
        print(f" Change returned: {change:.2f} AED")
        
        speak(f"{item_name} has been dispensed.")
        speak(f"Your cahnge is {change} dirhams.")
        
        print_receipt(item_name, item_price, money, change)
        
    else:
        print("Not enough money inserted.")
        speak("Insufficent money. Transection cancelled.")
else: 
    print("Invalid code entered.")
    speak("Invalid selection. please try again")
    


    

        
        
 