#define function hello

def main():
    name = input("What's your name? ")
    hello(name)


def hello(to = "meow") :
    print("Hello! " + to)
    
    
main()