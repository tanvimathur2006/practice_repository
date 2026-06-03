# import math

# n=7
# k=5
# print(math.comb(n,k))
# print(math.factorial(7))
# print(math.trunc(2.765))
# print(math.tau)

# import datetime
# x= datetime.datetime.now()
# x1= datetime.datetime(2026,6,2)
# print(x)
# print(x.year)
# print(x1)
# print(x1.year)

# import random
# cnum= random.randrange(0,100)
# unum= int(input("enter your number:"))
# if cnum>unum:
#     print("comp number", cnum, "is greater")
# elif unum>cnum:
#     print("comp number",cnum, "is smaller")
# else:
#     print("comp number",cnum,"is equal")


import os
os.chdir("D:\Coding\DS\try")
i=1

for file in os.listdir():
    src=file
    dst="assign"+ str(i) + ".txt"
    os.rename(src,dst)
    i+=1
    print(file)