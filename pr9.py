#Average using the Args 


def avg (*args):
    total = sum(args)
    avg = total / len(args)
    return avg 

result = avg(10,20,30,40,50,60,70,80,90)
print("Average = ",result)
