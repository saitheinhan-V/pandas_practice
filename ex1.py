import pandas as pd

mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)
# print(myvar)
print(myvar.loc[0]) #loc is used to access a group of rows and columns by label(s) or a boolean array. Here we are accessing the first row of the DataFrame using loc[0].
print(myvar.loc[[0,1]])