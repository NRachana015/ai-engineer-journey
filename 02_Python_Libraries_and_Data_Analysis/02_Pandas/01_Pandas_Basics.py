'''
1. Pandas is an open-source python lib used for data manipulation,data analysis,and data cleaning.
it provde powerful data structures to work with structured data such as tables,rows,columns.

Why do we use Pandas?

To handle missing valaues.
To read and write datasets.
To filter and sort data.
To analyze and summarize datasets.
To manipulate rows and columns.
To work with CSV and Excel files.

2. Installing Pandas

pip install pandas

3. Importing Pandas

import pandas as pd

4. Main Data Structures in Pandas

Pandas provides two main data structures:

1. Series
-A one-dimensional labeled array.
-Stores a single column of data.
-Can contain different data types.
# Example:
import pandas as pd

data = [10, 20, 30, 40]

series = pd.Series(data)

print(series)

2. DataFrame
-A two-dimensional labeled data structure.
-Contains rows and columns.
-Similar to a table in Excel or a database.
# Example:
import pandas as pd

data = {
    "Name": ["Ravi", "Priya", "Arun"],
    "Age": [21, 22, 23],
    "City": ["Chennai", "Hyderabad", "Bangalore"]
}

df = pd.DataFrame(data)

print(df)
'''
# FUNCTIONS
# pd.read.excel()
# pd.read_csv()

import pandas as pd
data=[12,23,42,12]
series=pd.Series(data)
print(series)


