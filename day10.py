import pandas as pd
import numpy as np
print(pd.date_range('05/20/2026',periods=10))

df=pd.read_csv("tips.csv")
print(pd.options.display.max_rows)
print(df.to_string()) #shows all the data rows and columns without system's max rows limitation
#res= df[df['total_bill']>40]
#print(res)
print(df['day'].value_counts())

df2=pd.read_json("tips.json")
print(df2.head())

#see the difference in both the below functions' output:
#print(df2.to_string)
#print(df2.to_string())

print(df.to_string())
df.fillna(500, inplace=True) #inplace means original dataset me changes honge
print(df.head())

x=df['total_bill'].mean()
df.fillna({'total_bill': x,'time': '-'}, inplace= True)
print(df)


#numpy:
print(np.__version__)

a= np.array([
    [1,2,3,4,5],
    [11,12,13,14,15]
 ])
print(a, type(a), a.dtype)

#array ke starting square brackets jitne honge utni hi uski dimension hogi
#eg: a=np.array([[1,2,3,4,5]] me 2 starting square brackets hai so it is 2 dimensional array

a1= np.array([
    'A','B','C'
])
print(a1, type(a1), a.dtype)

a2= np.ones((6,2,3)) #6 matrices of 2*3 dimensions having only 1's
print(a2)
# doubt: a3= np.ones((6,2), order= F)

#slicing in numpy array: (starting el, last el, jump)
a3= np.arange(1,10,2) 
print(a3)

a4= np.linspace(0,5, num=10) #(start el, end el, no of elements)
print(a4)