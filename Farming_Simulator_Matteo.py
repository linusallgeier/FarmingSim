import keyboard

money = 100
day = 1
pig_amount = 2
cow_amount = 2
chicken_amount = 2
animal_amount = 6
pig_hunger = 0
cow_hunger= 0
chicken_hunger = 0
meat_amount = 0

def feed_pig():
    global money, pig_hunger
    selected_amount = input("How many carrots do you want to feed the pig?")
    costs_carrots = int(selected_amount) * 0.5
    if costs_carrots <= money:
        pig_hunger = max(0, pig_hunger - int(selected_amount))
        money -= costs_carrots
    else:
        print("You don't have enough money for this purchase!") 

def feed_cow():
    global money, cow_hunger
    selected_amount = input("How much hay do you want to feed the cow?")
    costs_hay = int(selected_amount) * 0.5
    if costs_hay <= money:
        cow_hunger = max(0, cow_hunger - int(selected_amount))
        money -= costs_hay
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