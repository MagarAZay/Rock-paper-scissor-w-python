import random
option={1:'Rocks',2:'Paper',3:'Scissor'}
cpu = random.randint(1,3)
while True:
    choice=int(input('1 for Rock✊\n2 for Paper✋ \n3 for Scissor ✌️ \nChoose: '))
    if choice==0:
        print("ts pmo")
        break

    if choice not in option:
        print("Invalid!")

    else:
        print(f'You chose {option[choice]}')
        print(f'CPU chose {option[cpu]}')

    if choice == cpu:
        print('It\'s a Tie!')
    elif (cpu == 1 and choice == 2) or (cpu == 1 and choice== 3) or\
        (cpu == 2 and choice== 1) or (cpu == 2 and choice  == 3) or\
        (cpu == 3 and choice == 1)  or (cpu == 3 and choice == 2):
         print('You win!')

    else:
        print('You lost gng')
