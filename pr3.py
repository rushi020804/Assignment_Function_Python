#Eligible for voting or not 


def voting (Age):
    if age >= 18 :
        print ("You are eligible for voting ")

    else :
        print ("You are minor not eligible for voting ")

age = int(input("Enter your age :"))
voting(age)
