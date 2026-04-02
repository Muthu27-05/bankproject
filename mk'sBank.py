bal=10000
def withdraw(a,bal):
    bal-=a
    return bal
    #print(bal)
def deposit(a,bal):
    bal+=a
    return bal
def balance(bal):
    print(bal)
while True:
    print("1)withdraw\n2)deposit\n3)balance\n4)exit")
    m=int(input())
    print(bal)
    if (m==1):

        n=int(input("how much"))
        #bal-=n
        bal=withdraw(n,bal)
    elif(m==2):
        n=int(input("how much"))
        bal=deposit(n,bal)

    elif(m==3):
        balance(bal)
    else:
        break
