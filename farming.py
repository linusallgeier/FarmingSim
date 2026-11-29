from rich.console import Console

console = Console()

# butchering

money = 100
day = 1
pig_amount = 2
cow_amount = 2
chicken_amount = 2
pig_hunger = 0
cow_hunger = 0
chicken_hunger = 0

def feed_animal(animal):
    global money, pig_hunger, cow_hunger, chicken_hunger

    selected_amount = int(input(f"How much food do you want to feed? -> "))
    costs = selected_amount * 0.5

    if costs <= money:
        if animal == "pig":
            pig_hunger -= selected_amount
        elif animal == "cow":
            cow_hunger -= selected_amount
        elif animal == "chicken":
            chicken_hunger -= selected_amount

        money -= costs
    else:
        console.print("[red]You do not have enough money for this purchase![/red]")

def butcher_animal(animal):
    global pig_amount, cow_amount, chicken_amount

    selected_amount = int(input("How many do you want to butcher? -> "))

    if animal == "pig":
        if pig_amount - selected_amount < 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            return
        pig_amount -= selected_amount

    elif animal == "cow":
        if cow_amount - selected_amount < 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            return
        cow_amount -= selected_amount

    elif animal == "chicken":
        if chicken_amount - selected_amount < 2:
            console.print("[red]You are not able to own less than two animals. Otherwise you will not be able to reproduce animals.[/red]")
            return
        chicken_amount -= selected_amount

def breed_animal(animal):
    global money, pig_amount, cow_amount, chicken_amount

    selected_amount = int(input("How many do you want to breed? -> "))

    costs = selected_amount * 5
    
    if costs <= money:
        if animal == "pig":
            pig_amount += selected_amount
        elif animal == "cow":
            cow_amount += selected_amount
        elif animal == "chicken":
            chicken_amount += selected_amount

        money -= costs
    else:
        console.print("[red]You do not have enough money for this purchase![/red]")

while True:
    console.clear()

    console.print("[bold green]MY FARM:[/bold green]")

    console.print(f"[yellow]MONEY: {money}[/yellow]")
    console.print(f"[yellow]DAY: {day}[/yellow]\n\n")

    console.print("[bold green]MENU:[/bold green]")

    console.print("[1] feed animal")
    console.print("[2] butcher animal")
    console.print("[3] breed animal")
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
                breed_animal("pig")
    
            elif int(selected_animal) == 2:
                breed_animal("cow")
    
            elif int(selected_animal) == 3:
                breed_animal("chicken")