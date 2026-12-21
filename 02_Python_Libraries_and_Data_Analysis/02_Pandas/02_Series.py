'''
A Pandas Series is a one-dimensional labelled data structure.
It contains data values along with their corresponding indexes.
'''

# Creating a Series
import pandas as pd
wow=pd.Series([2,12,34,2,4,64,23])
print(wow)

# Series with integers, strings and floats (series can use different data types)
wow=pd.Series([21,45,"rachna",23.0,34.8])
print(wow)

# Custom indexes
# Custom indexes means giving your own labels to the values in a Pandas Series instead of using the default indexes (0, 1, 2, 3...)
wow=pd.Series([90,99,89],index=["Maths","Science","BIO"])
print(wow)

# - Dictionary keys become Series indexes.
# - Dictionary values become Series values.
fruits={
    "Apple":23,
    "Banana":24,
    "Mango":42
}
series=pd.Series(fruits)
print(series)

'''
 Accessing elements using indexes

 There are two ways to access these values:

 - loc (Location by label): Access a value using its index name.
   - marks.loc["Maths"] → 85

 - iloc (Integer location): Access a value using its numerical position.
   - marks.iloc[0] → 85
'''

import pandas as pd
marks={
    "maths":85,
    "physics":90,
    "Bio":99
}
marks=pd.Series(marks)
print(marks)
print(marks.loc["maths"])
print(marks.iloc[0])

# it is work like range 
print(marks.iloc[0:2])

# loc uses index labels and includes the ending label.
print(marks.loc["maths":"Bio"])

# Modifying Series values
# - loc → Modify using index labels.
# - iloc → Modify using positions.
import pandas as pd
marks={
    "maths":85,
    "physics":90,
    "Bio":99
}
marks=pd.Series(marks)
print(marks)

marks.iloc[1]=95
print(marks)

marks.loc[["maths"]]=[100]
print(marks)

# Series attributes (index, values, dtype, size)
import pandas as pd

marks = pd.Series(
    [85, 90, 78, 95],
    index=["Maths", "Science", "English", "Bio"]
)
print(marks.index)
print(marks.values)
print(marks.dtype)
print(marks.size)

# Series methods (head(), tail(), describe())
import pandas as pd
marks=pd.Series(
    [23,64,23],
    index=["Maths","Sci","Soc"]
)
print(marks)
print(marks.head())
print(marks.tail())
print(marks.describe())

#series with aggregation
import pandas as pd
marks=pd.Series([23,67,45,98,34,89])
print(marks.sum())
print(marks.min())
print(marks.max())
print(marks.mean())
print(marks.median())
print(marks.mode())
print(marks.std())
print(marks.var())

#aggrigate
import pandas as pd
marks=pd.Series([23,67,45,98,34,89])
marks.agg(["sum","min","max","mean","median","std","var"])
print(marks)

#arithmetic operators
import pandas as pd
s1=pd.Series([1,2,3,4,5])
s2=pd.Series([10,20,30,40,50])
print(s1+s2)
print(s1-s2)
print(s1*s2)
print(s1/s2)
print(s1**2)

#filtering
import pandas as pd
s=pd.Series([1,2,3,4,5])
print(s[s>1])

#handling missing values
import pandas as pd

s = pd.Series([10, None, 30])

print(s.isnull())
print(s.fillna(0))
print(s.dropna())

# - isnull() identifies missing values.
# - fillna(0) replaces missing values with zero.
# - dropna() removes missing values.
