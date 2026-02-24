import random
print("Game Start")

num = random.randint(0,100)
count = 0
while(True):
    a = int(input("Enter Your choice : "))
    if num<a:
        print("Number is smaller!!")
        count+=1
    elif num>a:
        print("Number is bigger!!")
        count+=1
    else:
        print("WIN!!!!!!!!!")
        break
print(f"You guessed the number in {count} times")

