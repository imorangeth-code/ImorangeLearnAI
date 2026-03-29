def main():
    x = int(input("What's x? "))
    if ch(x):
        print("Even")
    else :
        print("Odd")

def ch(x) :
    if x%2:
        return False
    else :
        return True

main()