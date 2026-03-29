def main():
    x = int(input("What's x? "))
    if ch(x):
        print("Even")
    else :
        print("Odd")

def ch(x) :
    return False if x%2 else True

main()