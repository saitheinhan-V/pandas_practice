import pandas as pd
#csv = common separated files
pd.options.display.max_rows = 9999 #This line sets the maximum number of rows to display when printing a DataFrame to 9999. By default, pandas will truncate the display of DataFrames that have more than a certain number of rows (usually 60). Setting this option allows you to see more rows when you print a DataFrame, which can be useful for larger datasets.

df = pd.read_csv('data.csv')

# print(df) 
print(df.head(10)) #This line prints the first 10 rows of the DataFrame df. The head() method is used to display the top n rows of a DataFrame, where n is specified as an argument (in this case, 10). If no argument is provided, it defaults to 5. This is useful for quickly inspecting the structure and contents of a DataFrame without printing the entire dataset.
print(df.tail())