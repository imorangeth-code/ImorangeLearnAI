"""
    yeah I need what is your name for this working 
    man
"""

#using seperate

## Ask user for their name
#name = input("What's your name? ")
#
##Say hello to user
#print("hello,",name,sep='')

#-----------------------------------------

#using end

# Ask user for their name
name = input("What's your name? ")

#Say hello to user
print("hello, ", end='')
print(name)

#---------------------------------------

#try printing the quotation mark

#print("hello, \"friend\"")

#-----------------------------------------

#using new feature of python

# Ask user for their name
name = input("What's your name? ")

#Say hello to user
print(f"hello, {name}")
