import pandas as pd

#arithmetic operations:
df= pd.DataFrame({ 'A':[1,2,3,4,5], 'B' : [10,20,30,40,50]})
df1= pd.DataFrame({ 'A':[11,22,33], 'B' : [100,200,300]}, index=[1,2,3])
print(df)
print("\n addition\n", df+5)
print("\n subtraction\n", df-5)

#performing arithmetic operations on two dataframes:
print(df1)
print("\n add: \n", df+df1) #jahan index ya value define nhi hai wahan automatically NaN display hoga which means 'Not a Number'

#concat:
#axis 0: rows and axis 1: columns
#inner join : intersection and outer join : union
one= pd.DataFrame({
    "id": [1,2,3,4],
    "name": ["A", "B", "C", "D"],
    "sub":["sub1", "sub2", "sub3", "sub4"],
    "marks": [78,40,38,95]
}, index=[1,2,3,4])
two= pd.DataFrame({
    "id":[1,2,3,4],
    "name": ["A1", "B1", "C1", "D1"],
    "sub":["sub1", "sub2", "sub3", "sub4"],
    "marks": [67,45,30,85]
}, index=[1,2,3,4])
#res=pd.concat([one,two], ignore_index=True)
res1=pd.concat([one,two], keys=['x','y']) #either keys or ignore_index can be used at a time
res2=pd.concat([one,two], axis=0) #row wise arrangement while concatenation
res3=pd.concat([one,two], axis=1) #column wise arrangement
print(res3)
print(res3)

#merge: merges by common column
#merge uses col-col, col-idx, idx-idx
res4= one.merge(two, on=["id", "sub"])
print(res4)
res5= one.merge(two,on="sub", how="outer")
res5= one.merge(two,on="sub", how="left")
print(res5)

#join: same as merge but uses index. it uses idx-idx that's why irl we use merge
res6= one.join(two, lsuffix="left", rsuffix="right") #Suffix ka kaam mainly same-name columns ko rename/distinguish karna hota hai after join/merge.
print(res6)





