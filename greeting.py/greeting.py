print("Hi there, what is your name?")
name = input()


while True:
    print("How old are you?")
    age = input()

    if "." in age:
        print("Please enter a valid age without decimals")
    else:
        break  
print("Well Hello, " + name + ", " + age + " years old, Welcome to python programming")