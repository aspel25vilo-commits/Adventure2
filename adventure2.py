import random 
p = {
    "health" : 10,
    "atack" : 2
}
player = p

g = {
    "health" : 3,
    "atack" : 1
}
goblin = g

s = {
    "health" : 5,
    "atack" : 2
}
skeleton = s

f = {
    "health" : 13,
    "atack" : 2
}
frankenstain = f

d = {
    "health" : 99,
    "atack" : 9
}
dragon = d

ghost = {
    "health" : 1,
    "atack" : 4
}

knight = {
    "health" : 7,
    "atack" : 3
}

hunter = {
    "health" : 4,
    "atack" : 3
}
min_lista = [{hunter}, {ghost}, {skeleton}, {goblin}]

d = min_lista[random.randint(0,len(min_lista)-1)]

life = True

while life == True:
    fight = input("you se a goblin will you attack yes or no")
   
    if fight == "yes":
        reslut1 = (goblin["health"]-player["atack"])
        print("the goblin has only this mush left", reslut1)
        goblin["health"] = reslut1
        if goblin["health"] <= 0:
            
            fight2 = input("the goblin is dead will you move on yes or no")
            if fight2 == "yes":
                enemy2 = input("you see a skeleton will you atack yes or no")
                
                if enemy2 == "yes":
                    reslut1 = (skeleton["health"]-player["atack"])
                    print("the skeleton has only this mush left", reslut1)
                    skeleton["health"] = reslut1
                    if skeleton["health"] <= 0:
                        life = False
                    

    if fight == "no":
        reslut2 = (player["health"]-goblin["atack"])
        print("you got atacked you have this mush left", reslut2)
        player["health"] = reslut2 
        if player < 1:
            life = False
    
        





min_lista = [{}, {}, {}]

d = min_lista[random.randint(0,len(min_lista)-1)]


random.randint


