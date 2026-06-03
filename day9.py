import pandas as pd
import numpy as np

df= pd.DataFrame({
    'col1': range(12),
    'col2': ['A']*3 + ['B']*3 + ['C']*3 + ['D']*3,
    'Date': pd.to_datetime(['2026-05-21','2026-05-22','2026-05-23']*4)
})  
print(df)

data= {
    'Course': ['cs','civil','cs','civil','cs'],
    'year': [1,2,1,1,3],
    'student': [100,150,200,120,90]
}
df2 = pd.DataFrame(data)
print(df2)
pivoted= df2.pivot_table(index='Course', columns="year", values="student", aggfunc="sum")
print(pivoted)
df2['marks']= df2['student'][:3]
print(df2)

#numpy:
data2={
    'Col1':[2,np.nan,np.nan,4],
    'Col2':[1,pd.NA,pd.NA,2]
}
df3=pd.DataFrame(data2)
print(df3)

print("\nMissing values:\n")
f= df3.fillna('-')
print(f)
f1=df3.ffill() #forward filling
f2=df3.bfill() #backward filling
print(f1)
print(f2)

data3=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
df4= pd.DataFrame(data3, index=['a','c','d'], columns=['one','two','three'])
df5= df4.reindex(['a','b','c','d','e','f'])
print(df4)
print(df5)
#removing the na values
print("\nHANDLING MISSING VALUES:")
# f=df.fillna('-')

#Forward fill
# f=df.ffill()
#We can set the limit also , if limit=1 then it can copy the forward value to one row only .
f2=df5.ffill(limit=1)
print(f2)

data4={
    'one': ["A","B","A","C","A","C","A"],
    'sc': ["X","Y","X","Z","Y","Z","Y"],
    'two': [5,60,7,2000,45,78,85]
}
df6= pd.DataFrame(data4)
print(df6)
gd= df6.groupby('one')['two'].sum()
gd2= df6.groupby(['one','sc'])['two'].sum()
print(gd)
print(gd2)

data5= { 'name': ['ABC','XYZ','PQR'], 'age': [28,22,34]}
df7= pd.DataFrame(data5)
res= df7.sort_values(by='age')
print(res)