import pandas as pd

a = [1,2,3,4,5]
myvar = pd.Series(a,index=["a","b","c","d","e"])
# print(myvar)
print(myvar["c"])