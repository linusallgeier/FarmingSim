import time
import os
import pickle

from rich.console import Console

console = Console()

class Farm:
    def __init__(self):
        self.money = 100
        self.day = 1
        self.meat_amount = 0
        self.fodder_amount = 0
        self.actions_remaining = 5

        self.animals = {
            "pig": [],
            "cow": [],
            "chicken": []
        }

    def animals_by_index(self, index):
         match index:
            case 0:
                return self.animals["pig"]
            case 1:
                return self.animals["cow"]
            case 2: 
                return self.animals["chicken"]                

    def count_animals_by_index(self, index):
        return len(self.animals_by_index(index))


farm = Farm()

class Animal:
    def __init__(self, kind, hunger_limit, meat_per_animal):
        self.kind = kind
        self.hunger = 0
        self.hunger_limit = hunger_limit
        self.meat_per_animal = meat_per_animal

    def feed(self):
        if farm.fodder_amount <= 0:
            console.print("[red]You don't have enough fodder![/red]")
            return False

        if farm.actions_remaining <= 0:
            return False

        self.hunger = max(0, self.hunger - 1)
        farm.actions_remaining -= 1
        farm.fodder_amount -= 1

        farm.actions_remaining = max(0, farm.actions_remaining - 1)

        return True

    def die(self):
        farm.animals[self.kind].remove(self)
        farm.actions_remaining = max(0, farm.actions_remaining - 1)
      
    def butcher(self):
        if len(farm.animals[self.kind]) <= 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            return False
        
        farm.meat_amount += self.meat_per_animal
        self.die()  

        farm.actions_remaining = max(0, farm.actions_remaining - 1)      

        return True    
        
    def breed(self, breed_partner):
        if self.kind != breed_partner.kind:
            console.print("[red]Cannot breed different kinds of animals![/red]")
            return False
        
        if self is breed_partner:
            console.print("[red]Cannot breed with yourself![/red]")
            return False

        child = Animal(self.kind, self.hunger_limit, self.meat_per_animal)

        farm.animals[self.kind].append(child)
        
        farm.actions_remaining = max(0, farm.actions_remaining - 1)    

        return True

def next_day():
    farm.day += 1
    farm.actions_remaining = 5

    for animal in farm.pigs + farm.cows + farm.chickens:
        animal.hunger += 1

        if animal.hunger >= animal.hunger_limit:
            animal.die()

def save_game(slot):
    filename = f"savegame_{slot}.pkl"

    with open(filename, "wb") as file:
        pickle.dump({
            "money": farm.money,
            "day": farm.day,
            "meat_amount": farm.meat_amount,
            "fodder_amount": farm.fodder_amount,
            "actions_remaining": farm.actions_remaining,
            "pigs": farm.pigs,
            "cows": farm.cows,
            "chickens": farm.chickens
        }, file)

    console.print(f"[green]Game saved in slot {slot}![/green]")
    time.sleep(2)

def load_game(slot):
    filename = f"savegame_{slot}.pkl"

    if not os.path.exists(filename):
        console.print("[red]No savegame found![/red]")
        return False

    with open(filename, "rb") as file:
        data = pickle.load(file)

    farm.money = data["money"]
    farm.day = data["day"]
    farm.meat_amount = data["meat_amount"]
    farm.fodder_amount = data["fodder_amount"]
    farm.actions_remaining = data["actions_remaining"]
    farm.pigs = data["pigs"]
    farm.cows = data["cows"]
    farm.chickens = data["chickens"]

    return True

def new_game():
    farm.money = 100
    farm.day = 1
    farm.meat_amount = 0
    farm.fodder_amount = 0
    farm.actions_remaining = 5
    farm.pigs = [Animal("pig", 5, 10) for _ in range(2)]
    farm.cows = [Animal("cow", 7, 20) for _ in range(2)]
    farm.chickens = [Animal("chicken", 3, 5) for _ in range(2)]

def input_integer(prompt, min_value, max_value):
    try:
        selected_option = int(input(prompt))

        if selected_option < min_value:
            console.print(f"[red]Input too small. Please enter a number between {min_value} and {max_value}[/red]")
            return False
        if  selected_option > max_value:
            console.print(f"[red]Input too large. Please enter a number between {min_value} and {max_value}[/red]")
            return False
        
        return selected_option
    except (TypeError, ValueError):
        console.print("[red]Invalid input. Please enter a valid number.[/red]")
        time.sleep(2)
        return False

while True:
    print("\033c", end="")

    console.print("[bold green]WELCOME![/bold green]")
    console.print("Please select an option:")
    console.print("[1] Start a new game")
    console.print("[2] Load a saved game")

    selected_option = input_integer("-> ", min_value=1, max_value=2)

    if selected_option is False:
        continue

    if selected_option == 1: # Start a new game
        new_game()
    elif selected_option == 2: # Load a saved game
        console.print("Please select a save slot:")
        console.print("[1] Slot 1")
        console.print("[2] Slot 2")
        console.print("[3] Slot 3")

        selected_slot = input_integer("-> ", min_value=1, max_value=3)

        if selected_slot is False:
            continue

        load_game(selected_slot)

    while True:
        print("\033c", end="")

        console.print(f"[bold green]RESOURCES:[/bold green]")
        console.print(f"MONEY: {farm.money} €")
        console.print(f"DAY: {farm.day}")
        console.print(f"PIGS: {len(farm.pigs)}")
        console.print("HUNGER: " + " ".join(f"[{pig.hunger}]" for pig in farm.pigs[:20]))
        console.print(f"COWS: {len(farm.cows)}")
        console.print("HUNGER: " + " ".join(f"[{cow.hunger}]" for cow in farm.cows[:20]))
        console.print(f"CHICKENS: {len(farm.chickens)}")
        console.print("HUNGER: " + " ".join(f"[{chicken.hunger}]" for chicken in farm.chickens[:20]))
        console.print(f"MEAT: {farm.meat_amount} kg")
        console.print(f"FODDER: {farm.fodder_amount} kg")
        console.print(f"{farm.actions_remaining} actions left\n\n")

        console.print("[bold green]MENU:[/bold green]")
        console.print("[1] feed animal")
        console.print("[2] butcher animal")
        console.print("[3] breed animal")
        console.print("[4] buy food")
        console.print("[5] sell meat")
        console.print("[6] next day")
        console.print("[7] save game")

        selected_action = input_integer("-> ", min_value=1, max_value=7)

        if selected_action is False:
            continue

        if farm.actions_remaining <= 0 and selected_action != 6:
            console.print("You don't have any actions remaining for today!")
            time.sleep(2)
            next_day()

            continue

        if selected_action == 1: # feed animal
            console.print("Please select an animal to feed:")
            console.print("[1] pig")
            console.print("[2] cow")
            console.print("[3] chicken")

            selected_animal = input_integer("-> ", min_value=1, max_value=3)

            if selected_animal is False:
                continue

            console.print("Please select an amount to feed:")

            selected_amount = input_integer("-> ", min_value=1, max_value=farm.count_animals_by_index(selected_animal))

            if selected_amount is False:
                continue

            for animal in farm.animals[selected_animal][:selected_amount]:
                animal.feed()

            continue

        elif selected_action == 2: # butcher animal
            console.print("Please select an animal to butcher:")
            console.print("[1] pig")
            console.print("[2] cow")
            console.print("[3] chicken")

            selected_animal = input_integer("-> ", min_value=1, max_value=3)

            if selected_animal is False:
                continue

            console.print("Please select an amount to butcher:")

            selected_amount = input_integer("-> ", min_value=1, max_value=farm.count_animals_by_index(selected_animal))

            if selected_amount is False:
                continue
                
            for animal in farm.animals[selected_animal][:selected_amount]:
                animal.butcher()

            continue

        elif selected_action == 3: # breed animal
            console.print("Please select an animal to breed:")
            console.print("[1] pig")
            console.print("[2] cow")
            console.print("[3] chicken")

            selected_animal = input_integer("-> ", min_value=1, max_value=3)

            if selected_animal is False:
                continue

            console.print("Please select an amount to breed:")

            selected_amount = input_integer("-> ", min_value=1, max_value=farm.count_animals_by_index(selected_animal))

            if selected_amount is False:    
                continue

            for animal in farm.animals[selected_animal][:selected_amount]:
                animal.breed(farm.animals[selected_animal][selected_amount]) 

            continue

        elif selected_action == 4: # buy fodder
            console.print("Please select an amount of fodder to buy (1 fodder = 3 €):")

            selected_amount = input_integer("-> ", min_value=1, max_value=len)

            if selected_amount is False:    
                continue

            costs = selected_amount * 3
            if costs > farm.money:
                console.print("You don't have enough money for this purchase.")
                time.sleep(2)

                continue

            farm.fodder_amount += selected_amount
            farm.money -= costs   

            continue
    
        elif selected_action == 5: # sell meat
            if farm.meat_amount <= 0:
                console.print("You don't have any meat to sell. Butcher animals to get new meat.")

                continue

            console.print("Please select an amount to sell")

            selected_amount = input_integer("-> ", min_value=1, max_value=farm.meat_amount)

            if selected_amount is False:
                continue

            gain = selected_amount * 5

            farm.meat_amount -= selected_amount
            farm.money += gain

        elif selected_action == 6: # next day
            next_day()

        elif selected_action == 7: # save game
            console.print("Please select a save slot:")
            console.print("[1] Slot 1")
            console.print("[2] Slot 2")
            console.print("[3] Slot 3")

            selected_slot = input_integer("-> ", min_value=1, max_value=3)

            if selected_slot is False:
                continue

            save_game(selected_slot)