from rich.console import Console
import time

console = Console()

money = 100
day = 1
meat_amount = 0
fodder_amount = 0
actions_remaining = 5
pigs = []
cows = []
chickens = []

class Animal:
    def __init__(self, kind, hunger_limit, meat_per_animal):
        self.kind = kind
        self.hunger = 0
        self.hunger_limit = hunger_limit
        self.meat_per_animal = meat_per_animal

    def feed(self):
        global actions_remaining, fodder_amount
        self.hunger = max(0, self.hunger - 1)
        actions_remaining = max(0, actions_remaining - 1)
        fodder_amount = max(0, fodder_amount - 1)

    def die(self, kind):
        global actions_remaining 
        if kind == "pig":
            pigs.remove(self)
        elif kind == "cow":
            cows.remove(self)
        elif kind == "chicken":
            chickens.remove(self)
      

    def butcher(self):
        global meat_amount, actions_remaining

        if self.kind == "pig":
            selected_list = pigs
        elif self.kind == "cow":
            selected_list = cows
        elif self.kind == "chicken":
            selected_list = chickens

        if len(selected_list) <= 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            return
        
        meat_amount += self.meat_per_animal
        self.die(self.kind)  

        actions_remaining = max(0, actions_remaining - 1)          
        
    def breed(self, breed_partner):
        global actions_remaining
        if self.kind != breed_partner.kind:
            console.print("[red]Cannot breed different kinds of animals![/red]")
            return
        
        if self is breed_partner:
            console.print("[red]Cannot breed with yourself![/red]")
            return

        child = Animal(self.kind, self.hunger_limit, self.meat_per_animal)
        
        if self.kind == "pig":
            pigs.append(child)
        elif self.kind == "cow":
            cows.append(child)
        elif self.kind == "chicken":
            chickens.append(child)

        actions_remaining = max(0, actions_remaining - 1)    

def next_day():
    global day, actions_remaining
    day += 1
    actions_remaining = 5


    for pig in pigs:
        pig.hunger += 1
        if pig.hunger >= pig.hunger_limit:
            pig.die("pig")

    for cow in cows:
        cow.hunger += 1
        if cow.hunger >= cow.hunger_limit:
            cow.die("cow")

    for chicken in chickens:
        chicken.hunger += 1
        if chicken.hunger >= chicken.hunger_limit:
            chicken.die("chicken")


pigs.append(Animal("pig", 10, 65))
pigs.append(Animal("pig", 10, 65))  
cows.append(Animal("cow", 20, 250))
cows.append(Animal("cow", 20, 250))
chickens.append(Animal("chicken", 5, 1))
chickens.append(Animal("chicken", 5, 1))

while True:
    print("\033c", end="")

    console.print("[bold green]MY FARM:[/bold green]")
    console.print(f"MONEY: {money} €")
    console.print(f"DAY: {day}")
    console.print(f"PIGS: {len(pigs)}")
    console.print(" ".join(f"[{pig.hunger}]" for pig in pigs))
    console.print(f"COWS: {len(cows)}")
    console.print(" ".join(f"[{cow.hunger}]" for cow in cows))
    console.print(f"CHICKENS: {len(chickens)}")
    console.print(" ".join(f"[{chicken.hunger}]" for chicken in chickens[:20]))
    console.print(f"MEAT: {meat_amount} kg")
    console.print(f"FODDER: {fodder_amount} kg")
    console.print(f"{actions_remaining} actions left\n\n")

    try:
        console.print("[bold green]MENU:[/bold green]")
        console.print("[1] feed animal")
        console.print("[2] butcher animal")
        console.print("[3] breed animal")
        console.print("[4] buy food")
        console.print("[5] sell meat")
        console.print("[6] next day")
        selected_action = int(input("-> "))
    except (TypeError, ValueError):
        console.print("[red]Invalid input. Please enter a valid number.[/red]")
        time.sleep(1)
        continue

    else:
        if selected_action not in range(1, 7):
            console.print("[red]Invalid input. Please select a number from 1 to 6.[/red]")
            time.sleep(1)
            continue

        if selected_action == 1:
            if actions_remaining != 0:
                try:
                    console.print("Which animal do you want to feed?")
                    console.print("[1] pig")
                    console.print("[2] cow")
                    console.print("[3] chicken")      
                    
                    selected_animal = int(input("-> "))
                except (TypeError, ValueError):
                    console.print("[red]Invalid input. Please enter a valid number.[/red]")
                    time.sleep(1)
                    continue
                else:
                    if selected_animal not in range(1, 4):
                        console.print("[red]Invalid input. Please select a number from 1 to 3.[/red]")
                        time.sleep(1)
                        continue
            
                try:
                    selected_amount = int(input("How many do you want to feed? -> "))
                except (TypeError, ValueError):
                    console.print("[red]Invalid input. Please enter a valid number.[/red]")
                    time.sleep(1)
                    continue
                else:
                    if selected_amount <= 0:
                        console.print("[red]Invalid input. Please enter a positive number.[/red]")
                        time.sleep(1)
                        continue

                    elif selected_animal == 1 and selected_amount > len(pigs):
                        console.print(f"[red]You only have {len(pigs)} pigs.[/red]")
                        time.sleep(1)
                        continue
                    elif selected_animal == 2 and selected_amount > len(cows):
                        console.print(f"[red]You only have {len(cows)} cows.[/red]")
                        time.sleep(1)
                        continue
                    elif selected_animal == 3 and selected_amount > len(chickens):
                        console.print(f"[red]You only have {len(chickens)} chickens.[/red]")
                        time.sleep(1)
                        continue
     
                if selected_animal == 1:
                    for pig in pigs[:selected_amount]:
                        pig.feed()
                elif selected_animal == 2:
                    for cow in cows[:selected_amount]:
                        cow.feed()
                elif selected_animal == 3:
                    for chicken in chickens[:selected_amount]:
                        chicken.feed()

            else:
                console.print("You don't have any actions remaining for today, go to sleep!") 
                time.sleep(1)           


        elif selected_action == 2:
            if actions_remaining != 0:
                try:
                    console.print("Which animal do you want to butcher?")
                    console.print("[1] pig")
                    console.print("[2] cow")
                    console.print("[3] chicken")
                    selected_animal = int(input("-> "))
                except (TypeError, ValueError):
                    console.print("[red]Invalid input. Please enter a valid number.[/red]")
                    time.sleep(1)
                    continue
                else:
                    if selected_animal not in range(1, 4):
                        console.print("[red]Invalid input. Please select a number from 1 to 3.[/red]")
                        time.sleep(1)
                        continue

                try:
                    selected_amount = int(input("How many do you want to butcher? -> "))
                except (TypeError, ValueError):
                    console.print("[red]Invalid input. Please enter a valid number.[/red]")
                    time.sleep(1)
                    continue
                else:
                    if selected_animal == 1:
                        selected_list = pigs
                    elif selected_animal == 2:
                        selected_list = cows
                    else:
                        selected_list = chickens

                    max_butchering = max(0, min(len(selected_list) - 2, actions_remaining))
                    if selected_amount <= 0:
                        console.print("[red]Invalid input. Please enter a positive number.[/red]")
                        time.sleep(1)
                        continue
                    elif selected_amount > max_butchering:
                        console.print(f"[red]You can butcher at most {max_butchering} animals of that kind today.[/red]")
                        time.sleep(1)
                        continue

                for animal in selected_list[:selected_amount]:
                    animal.butcher()

            else:
                console.print("You don't have any actions remaining for today, go to sleep!")
                time.sleep(1)


        elif selected_action == 3:
            if actions_remaining != 0:
                try:
                    console.print("Which animal do you want to breed?")
                    console.print("[1] pig")
                    console.print("[2] cow")
                    console.print("[3] chicken")
                    selected_animal = int(input("-> "))
                except (TypeError, ValueError):
                    console.print("[red]Invalid input. Please enter a valid number.[/red]")
                    time.sleep(1)
                    continue
                else:
                    if selected_animal not in range(1, 4):
                        console.print("[red]Invalid input. Please select a number from 1 to 3.[/red]")
                        time.sleep(1)
                        continue

                try:
                    selected_amount = int(input("How many do you want to breed? -> "))
                except (TypeError, ValueError):
                    console.print("[red]Invalid input. Please enter a valid number.[/red]")
                    time.sleep(1)
                    continue
                else:
                    if selected_animal == 1:
                        selected_list = pigs
                    elif selected_animal == 2:
                        selected_list = cows
                    else:
                        selected_list = chickens

                    if selected_amount <= 0:
                        console.print("[red]Invalid input. Please enter a positive number.[/red]")
                        time.sleep(1)
                        continue
                    elif len(selected_list) < 2:
                        console.print("[red]You need at least two animals of that kind to breed.[/red]")
                        time.sleep(1)
                        continue
                    elif selected_amount > actions_remaining:
                        console.print(f"[red]You can breed at most {actions_remaining} times today.[/red]")
                        time.sleep(1)
                        continue

                for _ in range(selected_amount):
                    selected_list[0].breed(selected_list[1])

            else:
                console.print("You don't have any actions remaining for today, go to sleep!")  
                time.sleep(1)          


        elif selected_action == 4:
            if actions_remaining != 0:
                try:
                    selected_amount = int(input("How much fodder do you want to buy? -> "))
                except (TypeError, ValueError):
                    console.print("[red]Invalid input. Please enter a valid number.[/red]")
                    time.sleep(1)
                    continue

                else:
                    if selected_amount <= 0:
                        console.print("[red]Invalid input. Please enter a positive number.[/red]")
                        time.sleep(1)
                        continue

                    costs = selected_amount * 3
                    if costs <= money:
                        fodder_amount += selected_amount
                        money -= costs
                        actions_remaining -= 1
                    else:
                        console.print("You don't have enough money to buy this much fodder.")

            else:
                console.print("You don't have any actions remaining for today, go to sleep!")
                time.sleep(1)        
    
        elif selected_action == 5:
            if actions_remaining != 0:
                if meat_amount > 0:
                    try:
                        selected_amount = int(input("How much meat do you want to sell? -> "))
                    except (TypeError, ValueError):
                        console.print("[red]Invalid input. Please enter a valid number.[/red]")
                        time.sleep(1)
                        continue
                    else:
                        if selected_amount <= 0:
                            console.print("[red]Invalid input. Please enter a positive number.[/red]")
                            time.sleep(1)
                            continue
                        elif selected_amount > meat_amount:
                            console.print(f"[red]You only have {meat_amount} kg of meat.[/red]")
                            time.sleep(1)
                            continue

                        meat_amount -= selected_amount
                        money += selected_amount * 5
                        actions_remaining -= 1
                else:
                    console.print("You don't have any meat to sell. Butcher animals to get new meat.")

            else:
                console.print("You don't have any actions remaining for today, go to sleep!")
                time.sleep(1)
                    

        elif selected_action == 6:
            next_day()
            