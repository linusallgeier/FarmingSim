<<<<<<< Updated upstream
import keyboard
=======
from rich.console import Console
import time
import keyboard

console = Console()
>>>>>>> Stashed changes

start_time = time.time()
day_length = 30

money = 100
day = 0
pig_amount = 2
cow_amount = 2
chicken_amount = 2
animal_amount = 6
pig_hunger = 0
cow_hunger= 0
chicken_hunger = 0
meat_amount = 0

<<<<<<< Updated upstream
def feed_pig():
    global money, pig_hunger
    selected_amount = input("How many carrots do you want to feed the pig?")
    costs_carrots = int(selected_amount) * 0.5
    if costs_carrots <= money:
        pig_hunger = max(0, pig_hunger - int(selected_amount))
        money -= costs_carrots
=======
def feed_animal(animal):
    global money, pig_hunger, cow_hunger, chicken_hunger

    selected_amount = int(input("How much food do you want to feed? -> "))
    costs = selected_amount * 5

    if costs <= money:
        if animal == "pig":
            pig_hunger = max(0, min(50, pig_hunger - selected_amount))
        elif animal == "cow":
            cow_hunger = max(0, min(80, cow_hunger - selected_amount))
        elif animal == "chicken":
            chicken_hunger = max(0, min(30, chicken_hunger - selected_amount))

        money = max(0, money - costs)
>>>>>>> Stashed changes
    else:
        print("You don't have enough money for this purchase!") 

<<<<<<< Updated upstream
def feed_cow():
    global money, cow_hunger
    selected_amount = input("How much hay do you want to feed the cow?")
    costs_hay = int(selected_amount) * 0.5
    if costs_hay <= money:
        cow_hunger = max(0, cow_hunger - int(selected_amount))
        money -= costs_hay
=======
def butcher_animal(animal):
    global pig_amount, cow_amount, chicken_amount, animal_amount, meat_amount

    selected_amount = int(input("How many do you want to butcher? -> "))

    if animal == "pig":
        if pig_amount - selected_amount < 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            time.sleep(2)
            return
        pig_amount -= selected_amount
        animal_amount = max(6, animal_amount - selected_amount)
        meat_amount += 65 * selected_amount

    elif animal == "cow":
        if cow_amount - selected_amount < 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            time.sleep(2)
            return
        cow_amount -= selected_amount
        animal_amount = max(6, animal_amount - selected_amount)
        meat_amount += 250 * selected_amount

    elif animal == "chicken":
        if chicken_amount - selected_amount < 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            time.sleep(2)
            return
        chicken_amount -= selected_amount
        animal_amount = max(6, animal_amount - selected_amount)
        meat_amount += 1 * selected_amount

def breed_animal(animal, cost_affector):
    global money, pig_amount, cow_amount, chicken_amount, animal_amount

    selected_amount = int(input("How many do you want to breed? -> "))

    costs = selected_amount * cost_affector
    
    if costs <= money:
        if animal == "pig":
            pig_amount += selected_amount
            animal_amount = min(50, animal_amount + selected_amount)
        elif animal == "cow":
            cow_amount += selected_amount
            animal_amount = min(50, animal_amount + selected_amount)
        elif animal == "chicken":
            chicken_amount += selected_amount
            animal_amount = min(50, animal_amount + selected_amount)

        money = max(0, money - costs)
>>>>>>> Stashed changes
    else:
        print("You don't have enough money for this purchase!")

def feed_chicken():
    global money, chicken_hunger
    selected_amount = input("How much grain do you want to feed the chicken?")
    costs_grain = int(selected_amount) * 0.5
    if costs_grain <= money:
        chicken_hunger = max(0, chicken_hunger - int(selected_amount))
        money -= costs_grain
    else:
        print("You don't have enough money for this purchase!")


def butcher_pig():
    global pig_amount
    selected_amount = input("How many pigs do you want to butcher?")
    if int(pig_amount) > 2:
        animal_amount = max(6, animal_amount - int(selected_amount))
        pig_amount = max(2, pig_amount - int(selected_amount))
        meat_amount += 30
    else:
        print("You are not able to have less than 2 pigs. Otherwise you will not be able to produce new pigs.")     

def butcher_cow():
    global cow_amount
    selected_amount = input("How many cows do you want to butcher?")
    if int(cow_amount) > 2:
        animal_amount = max(6, animal_amount - int(selected_amount))
        cow_amount = max(2, cow_amount - int(selected_amount))
        meat_amount += 30
    else:
       print("You are not able to have less than 2 cows. Otherwise you will not be able to produce new cows.") 

def butcher_chicken():
    global chicken_amount
    selected_amount = input("How many chickens do you want to kill?")
    if chicken_amount > 2:
        animal_amount = max(6, animal_amount - int(selected_amount))
        chicken_amount = max(2, chicken_amount - int(selected_amount)) 
        meat_amount += 30
    else:
        print("You are not able to have less than 2 chickens. Otherwise you will not be able to produce new chickens.")


def breed_pig():
    global animal_amount, pig_amount
    selected_amount = input("How many pigs do you want to breed?")
    if int(animal_amount) < 50:
        animal_amount = min(50, animal_amount + int(selected_amount))
        pig_amount += int(selected_amount)
    else:
        print("You have too many animals in your farm. Butcher old animals to breed new ones.")     
 
def breed_cow():
    global animal_amount, cow_amount
    selected_amount = input("How many cows do you want to breed?")
    if int(animal_amount) < 50:
        animal_amount = min(50, animal_amount + int(selected_amount))
        cow_amount += int(selected_amount)
    else:
        print("You have too many animals in your farm. Butcher old animals to breed new ones.") 

def breed_chicken():
    global animal_amount, chicken_amount
    selected_amount = input("How many chickens do you want to breed?")
    if int(animal_amount) < 50:
        animal_amount = min(50, animal_amount + int(selected_amount))
        chicken_amount += int(selected_amount)
    else:
        print("You have too many animals in your farm. Butcher old animals to breed new ones.")              

while True:
<<<<<<< Updated upstream
   print("MONEY:", money, "€")
   print("DAY:", day)

   print("[1] feed animal")
   print("[2] butcher animal")
   print("[3] breed animal")
   selected_action = input("->")
   if int(selected_action) == 1:
       print("Which animal do you want to feed?")
       print("[1] pig")
       print("[2] cow")
       print("[3] chicken")
       selected_animal = input("->")
       if int(selected_animal) == 1:
           feed_pig()

       elif int(selected_animal) == 2:
           feed_cow()

       else:
           feed_chicken()
=======
    while not keyboard.is_pressed("enter"):
     day = ((time.time() - start_time) // day_length)
     console.clear()
     pig_hunger += 8
     cow_hunger += 8
     chicken_hunger += 8

     console.print("[bold green]MY FARM:[/bold green]")

     console.print(f"[yellow]MONEY: {money}€[/yellow]")
     console.print(f"[yellow]DAY: {day}[/yellow]")
     console.print(f"[yellow]PIGS: {pig_amount}[/yellow]")
     console.print(f"[yellow]COWS: {cow_amount}[/yellow]")
     console.print(f"[yellow]CHICKENS: {chicken_amount}[/yellow]")
     console.print(f"[yellow]MEAT: {meat_amount}kg[/yellow]\n\n")

     time.sleep(1)

    if pig_hunger > 41:
         console.print("Warning! Your pigs are about to starve to death, feed them before they die!")

    elif cow_hunger > 71:
         console.print("Warning! Your cows are about to starve to death, feed them before they die!")    

    elif chicken_hunger > 21:
         console.print("Warning! Your chickens are about to starve to death, feed them before they die!")    

    console.print("[bold green]MENU:[/bold green]")

    console.print("[1] feed animal")
    console.print("[2] butcher animal")
    console.print("[3] breed animal")
    console.print("[4] sell meat")
    selected_action = input("->")
    if int(selected_action) == 1:
        console.print("Which animal do you want to feed?")
        console.print("[1] pig")
        console.print("[2] cow")
        console.print("[3] chicken")
        selected_animal = input("->")
        if int(selected_animal) == 1:
           feed_animal("pig")

        elif int(selected_animal) == 2:
           feed_animal("cow")

        else:
           feed_animal("chicken")
>>>>>>> Stashed changes

   elif int(selected_action) == 2:
       print("Which animal do you want to butcher?")
       print("[1] pig")
       print("[2] cow")
       print("[3] chicken")
       selected_animal = input("->")
       if int(selected_animal) == 1:
           butcher_pig()
       
       elif int(selected_animal) == 2:
           butcher_cow()
       
       else:
           butcher_chicken()   

<<<<<<< Updated upstream
   else:
       print("Which animal do you want to breed?") 
       print("[1] pig")
       print("[2] cow")
       print("[3] chicken")
       selected_animal = input("->")
       if int(selected_animal) == 1:
            breed_pig()
              
       elif int(selected_animal) == 2:
            breed_cow()
              
       else:
            breed_chicken()                   
=======
    elif int(selected_action) == 3:
       console.print("Which animal do you want to breed?") 
       console.print("[1] pig")
       console.print("[2] cow")
       console.print("[3] chicken")
       selected_animal = input("->")
       if int(selected_animal) == 1:
            breed_animal("pig", 65)
              
       elif int(selected_animal) == 2:
            breed_animal("cow", 250)
              
       else:
            breed_animal("chicken", 1)                  

    elif int(selected_action) == 4: 
        if meat_amount > 0:
            selected_amount = int(input("How much meat do you want to sell?"))
            meat_amount = max(0, meat_amount - selected_amount)
            money += selected_amount * 5

        else:
            console.print("You don't have any meat to sell. Butcher animals to collect their meat.")
            time.sleep(2)         
>>>>>>> Stashed changes
