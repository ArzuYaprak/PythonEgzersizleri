import random
import os

while True:
    os.system("cls")
    randomm = random.randint(1,9)
    
    number = int(input("Enter a number : "))
    print("keep numbber your mind : ",randomm)
    
    if number == randomm:
        print("Congratulations!")
        quit()
        
    else:
        input("if you play again,you click to enter.")
        
    