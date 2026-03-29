def main():
    x = int(input("What's x? "))
    if ch(x):
        print("Even")
    else :
        print("Odd")

def ch(x) :
    return not(x%2)

main()