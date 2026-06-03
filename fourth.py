import pandas as pd

# data= [10,20,30,40]
# ps= pd.Series(data, index= ['a','b','c','d'], dtype='float', name= "Integer Series")
# print(ps)
# print(type(ps))

#dictionary data:
# data={
#     "sub": ["python","java","c++"],
#     "marks": [85,90,80]
# }
# df=pd.DataFrame(data)
# print(df)
# print(type(df))
# print(pd.__version__)

#accessing/indexing elements:
data=[90,80,87,45,76]
df=pd.Series(data, index=['a','b','c','d','e'])
print(df['c'])

data1={'day1': 400, 'day2': 450}
df=pd.Series(data1, index=['day1'])
print(df)

data2={
    "qmarks": [420,380,390],
    "duration": [50,40,45]
}
df2=pd.DataFrame(data2)
print(df2)
#loc[]: labeled based row selection
#single bracket: select row having given index(returns series)
#double bracket: returns a df
print(df2.loc[[0]]) #double square bracket se index o wali value "tabular format" me aayega
print(df2.loc[[0,2,1]]) #select rows in custom order i.e. order specify kara hai display karate waqt
df2.index = ['d1','d2','d3'] #changes default row indexes
print(df2)

res=df2.columns
print(res)

df2.columns= ['s1','s2']
print(df2)

#df3= pd.DataFrame([['a','b',1,2],['c','d',34,35],['e','f',5,6],['g','h',7,8]], columns)
df3= pd.DataFrame([['a','b'],['c','d'],['e','f'],['g','h']], columns=['col1','col2'])
print(df3)
df3.index=['r1','r2','r3','r4']
res= df3.loc['r1':'r4', 'col1':'col2']
print(res)
res2= df3.drop('r1')
print(res2)
# drop row where columns C is 0:
res3= df3[df3['col2']!=0]
print(res3)

#different example of drop:
df = pd.DataFrame({'A':[1,2,3,4,5],'B':[4,5,6,7,8],'C':[9,10,11,12,0]}, index = ['r1','r2','r3','r4','r5'])
print(df)
# drop row where columns C is 0
result = df[df["C"]!=0]
print(result,"\n")
print(result['C'])


