'''
A DataFrame is a two-dimensional tabular data structure consisting of rows and columns.
'''
# Examples
import pandas as pd
wow=pd.DataFrame({
    "a":[1,2,4,6],"b":[3,7,4,9]
})
print(wow)

# loc and iloc
import pandas as pd
wow=pd.DataFrame({
    "z":[23,12,54,3436,45]
    ,"y":[98,56,87,34,24]
})
print(wow.loc[0:3])
print(wow.iloc[0:3])

# #aggrigate
wow=pd.DataFrame({
    "wow":[8,56,34,123,1]
    ,"wow2":[75,13,531,2,3]
})
print(wow.sum())
print(wow.diff())

# indexing
import pandas as pd
wow=pd.DataFrame({
    "z":[23,12,54,3436,45]
    ,"y":[98,56,87,34,24]
})
print(wow["z"])
print(wow["y"])

# filtering
import pandas as pd
wow=pd.DataFrame({
    89,54,23,1423,13,232
})
print(wow>89)

# groupbyyyyy
import pandas as pd
data={
    "Department":["HR","IT","Sales"],
    "Salary":[20000,468388,890394]
}
df=pd.DataFrame(data)
print(df.groupby("Department")["Salary"].sum())

#slicing
import pandas as pd
data={
    "Name":["Rachana","Sony","Shiv"],
    "Age":[22,21,24],
    "Marks":[39,69,74]
    }
df=pd.DataFrame(data)
print(df.iloc[0:2])

#groupbyyyyy
import pandas as pd
data={
    "Department":["HR","IT","Sales"],
    "Salary":[20000,468388,890394]
}
df=pd.DataFrame(data)
print(df.groupby("Department")["Salary"].sum())


#join
import pandas as pd
print("\n----1DataFrame.join----")
df1=pd.DataFrame({"A":[1,2,3]},index=[1,2,3])
df2=pd.DataFrame({"B":[4,5,6]},index=[1,2,3])
print(df1.join(df2))

#mergeeee
import pandas as pd
print("\n-----2 merge()-----")
df1=pd.DataFrame({"A":[1,2,3],"B":[4,5,6]})
df2=pd.DataFrame({"A":[1,2,3],"C":[7,8,9]})
print(pd.merge(df1,df2))

#concat
import pandas as pd
print("\n-----3 concat()-----")
df1=pd.DataFrame({"A":[1,2,3],"B":[4,5,6]})
df2=pd.DataFrame({"A":[1,2,3],"C":[7,8,9]})
print(pd.concat([df1,df2]))

#merge order
import pandas as pd
print("\n-----4 merge_order()-----")
df1=pd.DataFrame({"A":[1,2,4]})
df2=pd.DataFrame({"A":[1,6,5]})
print(pd.merge_ordered(df1,df2))

#merge asof
import pandas as pd
df1 = pd.DataFrame({"A": ["Y", "D"],"time": [3, 5]})
df2 = pd.DataFrame({"time": [2, 4],"value": [20, 23]})
print(pd.merge_asof(df1, df2, on="time"))


#compare
import pandas as pd
df1=pd.DataFrame({"A":[4,9,7]})
df2=pd.DataFrame({"A":[3,9,4]})
print(df1.compare(df2))
print(df1.equals(df2))
print(df1==df2)


#combine_first
import pandas as pd
df1=pd.DataFrame({"A":[None,4,None]})
df2=pd.DataFrame({"A":[1,None,7]})
print(df1.combine_first(df2))

#pivot
data={
    "Name":["Rachana","sony"],
     "Dep":["CSM","MECH"],
     "Salary":[20000,56344444]
     }
df=pd.DataFrame(data)
print(df)

pivot=pd.pivot_table(df,columns="Name",index="Salary",aggfunc="sum")


#crosstab
data={
    "Gender":["Male","Female","Male","Male","Female","Female","Male"],
    "Dep":["HR","Sales","HR","HR","Sales","IT","IT"]
}
df=pd.DataFrame(data)

ct=pd.crosstab(df["Dep"],df["Gender"])
print(ct)