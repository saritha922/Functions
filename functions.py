def fact():
    n=int(input("Enter the num :"))
    f=1
    for x in range(1,n+1):
        f*=x
    print(f)
fact()
                           #Factorial 


def prime():
    n=int(input("Enter the num:"))
    count=0
    for x in range(2,n+1):
        if n%x==0:
            count+=1
    if count==1:
        print("Prime")
    else:
        print("Not Prime")
prime()                                       #Prime 


def string():
    n=input("Enter text :")
    count=0
    for x in n:
        if x in 'aeiouAEIOU':
            count+=1
    print(count)
string()                          #string


def fib():
    n=int(input("Enter num:"))
    a=0
    b=1
    for x in range(n):
        print(a)
        a,b=b,a+b
fib()               #Fabonacci


def calc():
    n=int(input("Enter first num :"))
    m=int(input("Enter second num :"))
    op=input("Enter operator(+,-,*,%) :")
    if op=='+':
        print(f'{n}+{m}=',n+m)
    elif op=='-':
        print(f'{n}+{m}=',n-m)
    elif op=='*':
        print(f'{n}+{m}=',n*m)
    elif op=='%':
        if n >0 and m>0:
            print(f'{n}+{m}=',n%m)
        else:
            print("The number must be > 0")
    else:
        ("Enter Valid Operator")
calc()                                          #Calculator



def palin():
    n=input("Enter text :")
    rev=""
    for x in n:
        rev=x+rev
    if n==rev:
        print("Palindrome")
    else:
        print("Not Palindrome")
palin()                                 #String Palindrome


def words():
    n = input("Enter a sentence: ")
    words = n.split()
    count = 0

    for x in words:
        count += 1

    print(count)
words()                               #Count words


def sorting():
    n = [5, 2, 8, 1, 3]

    for x in range(len(n)):
        for y in range(len(n) - 1):
            if n[y] > n[y + 1]:
                n[y], n[y + 1] = n[y + 1], n[y]

    return n

print(sorting())                   #Sorting
 













