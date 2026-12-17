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
        global actions_remaining
        self.hunger = max(0, self.hunger - 1)
        actions_remaining = max(0, actions_remaining - 1)
       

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

        daily_action_limit = 5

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


    console.print("[bold green]MENU:[/bold green]")

    if daily_action_limit <= 0:
        console.print("[red]You have reached your daily action limit. Please proceed to the next day.[/red]")
        input("Press Enter to continue...")
        Animal.next_day()
        continue
    else:
        console.print(f"[yellow]{daily_action_limit} actions remaining[/yellow]")
        console.print("[1] feed animal")
        console.print("[2] butcher animal")
        console.print("[3] breed animal")
        console.print("[4] buy food")
        console.print("[5] sell meat")
        console.print("[6] next day")
        selected_action = int(input("-> "))

    if selected_action == 1:
        if actions_remaining != 0:
            selected_amount = int(input("How many do you want to feed? -> "))
            console.print("Which animal do you want to feed?")
            console.print("[1] pig")
            console.print("[2] cow")
            console.print("[3] chicken")

            selected_animal = int(input("-> "))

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

        daily_action_limit -= 1

    elif selected_action == 2:
        if selected_action != 0:
            selected_amount = int(input("How many do you want to butcher? -> "))
            console.print("Which animal do you want to butcher?")
            console.print("[1] pig")
            console.print("[2] cow")
            console.print("[3] chicken")

            selected_animal = int(input("-> "))         

            if selected_animal == 1:
                for pig in pigs[:selected_amount]:
                    pig.butcher()
            elif selected_animal == 2:
                for cow in cows[:selected_amount]:
                    cow.butcher()
            elif selected_animal == 3:
                for chicken in chickens[:selected_amount]:
                    chicken.butcher()

        else:
            console.print("You don't have any actions remaining for today, go to sleep!")
            time.sleep(1)

        daily_action_limit -= 1

    elif int(selected_action) == 3:
        if actions_remaining != 0:
            selected_amount = int(input("How many do you want to breed? -> "))
            console.print("Which animal do you want to breed?")
            console.print("[1] pig")
            console.print("[2] cow")
            console.print("[3] chicken")

            selected_animal = int(input("-> "))

            if selected_animal == 1:
                for pig in pigs[:selected_amount]:
                    pigs[0].breed(pigs[1])
            elif selected_animal == 2:
                for cow in cows[:selected_amount]:
                    cows[0].breed(cows[1])
            elif selected_animal == 3:
                for chicken in chickens[:selected_amount]:
                    chickens[0].breed(chickens[1])

        else:
            console.print("You don't have any actions remaining for today, go to sleep!")  
            time.sleep(1)          

        daily_action_limit -= 1

    elif selected_action == 4:
        if actions_remaining != 0:
            selected_amount = int(input("How much fodder do you want to buy? -> "))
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
                selected_amount = int(input("How much meat do you want to sell? -> "))
                meat_amount = max(0, meat_amount - selected_amount)
                money += selected_amount * 5
                actions_remaining -= 1
            else:
                console.print("You don't have any meat to sell. Butcher animals to get new meat.")

        else:
            console.print("You don't have any actions remaining for today, go to sleep!")
            time.sleep(1)
                   

    elif selected_action == 6:
        Animal.next_day()
        