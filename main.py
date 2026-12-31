import random
'''1 = snack
-1 = water
0 = gun'''
c = random.choice([1,-1,0])
yourstr = input("enter your choice : ").lower().strip()
yourdict ={"s": 1,"w": -1,"g": 0}
reversedict = {1: "s",-1 :"w",0 :"g"}
you = yourdict[yourstr]
print(f"you chose{reversedict[you]} \n c chose {reversedict[c]}")
if (c == you):
    print("its a draw")
else:
    if(c == -1 and you == 1):
        print("you win")
        
    elif (c ==1 and you ==-1):
        print ("you loss") 
        
    elif(c== 0 and you ==1):
        print("you loss") 
    elif(c ==1 and you ==0):
        print("you win")
    elif(c==0 and you == -1):
        print("you win")
    elif (c == -1 and you ==0):
        print("you loss")
                              
    else:
        print("somthing wrong")       