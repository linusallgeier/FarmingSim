from rich.console import Console
import time
import keyboard

console = Console()

start_time = time.time()
day_length = 30

money = 100
day = 1
pig_amount = 2
cow_amount = 2
chicken_amount = 2
animal_amount = pig_amount + cow_amount + chicken_amount
meat_amount = 0
pig_hunger = 0
cow_hunger = 0
chicken_hunger = 0

def feed_animal(animal):
    global money, pig_hunger, cow_hunger, chicken_hunger

    selected_amount = int(input("How much food do you want to feed? -> "))
    costs = selected_amount * 5

    if costs <= money:
        if animal == "pig":
            pig_hunger = max(0, pig_hunger - selected_amount)
        elif animal == "cow":
            cow_hunger = max(0, cow_hunger - selected_amount)
        elif animal == "chicken":
            chicken_hunger = max(0, chicken_hunger - selected_amount)

        money = max(0, money - costs)
    else:
        console.print("[red]You do not have enough money for this purchase![/red]")
        time.sleep(2)

def butcher_animal(animal):
    global pig_amount, cow_amount, chicken_amount, animal_amount, meat_amount

    selected_amount = int(input("How many do you want to butcher? -> "))

    if animal == "pig":
        if pig_amount - selected_amount < 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            time.sleep(2)
            return
        pig_amount -= selected_amount
        animal_amount -= selected_amount
        meat_amount += 65 * selected_amount

    elif animal == "cow":
        if cow_amount - selected_amount < 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            time.sleep(2)
            return
        cow_amount -= selected_amount
        animal_amount -= selected_amount
        meat_amount += 250 * selected_amount

    elif animal == "chicken":
        if chicken_amount - selected_amount < 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            time.sleep(2)
            return
        chicken_amount -= selected_amount
        animal_amount -= selected_amount
        meat_amount += 1 * selected_amount

def breed_animal(animal, cost_affector):
    global money, pig_amount, cow_amount, chicken_amount, animal_amount

    selected_amount = int(input("How many do you want to breed? -> "))
    costs = selected_amount * cost_affector
    
    if costs <= money:
        if animal == "pig":
            pig_amount += selected_amount
            animal_amount += selected_amount
        elif animal == "cow":
            cow_amount += selected_amount
            animal_amount += selected_amount
        elif animal == "chicken":
            chicken_amount += selected_amount
            animal_amount += selected_amount

        money = max(0, money - costs)
    else:
        console.print("[red]You do not have enough money for this purchase![/red]")
        time.sleep(2)

while True:
    while not keyboard.is_pressed("enter"):
        print("\033c", end="")
        day = int((time.time() - start_time) // day_length)

        console.print("[bold green]MY FARM:[/bold green]")
        console.print(f"MONEY: {money} €")
        console.print(f"DAY: {day}")
        console.print(f"PIGS: {pig_amount}")
        console.print(f"COWS: {cow_amount}")
        console.print(f"CHICKENS: {chicken_amount}")
        console.print(f"MEAT: {meat_amount} kg\n\n")

        time.sleep(0.1)

    console.print("[bold green]MENU:[/bold green]")

    console.print("[1] feed animal")
    console.print("[2] butcher animal")
    console.print("[3] breed animal")
    console.print("[4] sell meat")
    selected_action = input("-> ")

    if int(selected_action) == 1:
        console.print("Which animal do you want to feed?")
        console.print("[1] pig")
        console.print("[2] cow")
        console.print("[3] chicken")

        selected_animal = input("-> ")

        if int(selected_animal) == 1:
            feed_animal("pig")

        elif int(selected_animal) == 2:
            feed_animal("cow")

        elif int(selected_animal) == 3:
            feed_animal("chicken")

    elif int(selected_action) == 2:
        console.print("Which animal do you want to butcher?")
        console.print("[1] pig")
        console.print("[2] cow")
        console.print("[3] chicken")

        selected_animal = input("-> ")

        if int(selected_animal) == 1:
            butcher_animal("pig")

        elif int(selected_animal) == 2:
            butcher_animal("cow")

        elif int(selected_animal) == 3:
            butcher_animal("chicken")

    elif int(selected_action) == 3:
            console.print("Which animal do you want to breed?")
            console.print("[1] pig")
            console.print("[2] cow")
            console.print("[3] chicken")
    
            selected_animal = input("-> ")
    
            if int(selected_animal) == 1:
                breed_animal("pig", 65)
    
            elif int(selected_animal) == 2:
                breed_animal("cow", 250)
    
            elif int(selected_animal) == 3:
                breed_animal("chicken", 1)

    elif int(selected_action) == 4:
            if meat_amount > 0:
                selected_amount = int(input("How much meat do you want to sell? -> "))
                meat_amount = max(0, meat_amount - selected_amount)
                money += selected_amount * 5

            else:
                console.print("You don't have any meat to sell. Butcher animals to get new meat.")    