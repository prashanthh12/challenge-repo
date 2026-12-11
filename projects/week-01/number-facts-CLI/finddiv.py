def getDiv(no):
    divisors=[]
    for i in range(1,no+1):
        if no%i==0:
            divisors.append(i)
    return divisors
print(getDiv(24))