def multiply(a, b):
    c = a * b
    return c

def add(a, b):
    c = a + b
    return c

def subtract(a, b):
    c = a - b
    return c

def divide(a, b):
    if b != 0:
        c = a / b
        return c
    else:
        c = "Can't divide by zero!"
        return c
    
ended = False
while ended == False:
    first = input('Would you like to add, multiply, divide, or subtract? Type + - / or *.\n')

    num1 = int(input('First number: '))
    num2 = int(input('Second number: '))

    if first == '+':
        print(add(num1, num2))
    elif first == '-':
        print(subtract(num1, num2))
    elif first == '*':
        print(multiply(num1, num2))
    elif first == '/':
        print(divide(num1, num2))
    else:
        print('You forgot to type + - / or *.')
    

    a = input('Would you like to try again? Or, type exit to exit.')
    if a == 'exit':
        ended = True