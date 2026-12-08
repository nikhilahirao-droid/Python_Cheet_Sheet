# pyright: reportUndefinedVariable=false

# PANDAS — COMPLETE EXAM CHEAT SHEET
# Module 3.2 | Short meaning + syntax
# Based on the Pandas lecture PPT

# IMPORT
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. PANDAS BASICS
# Pandas = library for data manipulation and analysis.
# Series = 1-dimensional labelled data.
# DataFrame = 2-dimensional table of rows and columns.
# Index = row labels.
print(pd.__version__)

# SERIES
s = pd.Series([10, 20, 30])
s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])

# 2. CREATING DATAFRAMES
# From dictionary
df = pd.DataFrame({
    'Name': ['Amit', 'Riya', 'Zoe'],
    'Age': [23, 21, 20],
    'Marks': [88, 75, 95]
})

# From list of lists
df = pd.DataFrame(
    [['Amit', 23, 88], ['Riya', 21, 75]],
    columns=['Name', 'Age', 'Marks']
)

# From list of dictionaries
df = pd.DataFrame([
    {'Name': 'Amit', 'Marks': 88},
    {'Name': 'Riya', 'Marks': 75}
])

# From NumPy array
arr = np.array([[1, 2], [3, 4]])
df = pd.DataFrame(arr, columns=['A', 'B'])

# Set a column as row index / restore default index
df = df.set_index('Name')
df = df.reset_index()

# 3. ADDING ROWS AND COLUMNS
df['Grade'] = ['A', 'B', 'A']          # Add column
df['Passed'] = True                    # Scalar repeats for every row
df.insert(1, 'City', ['Pune', 'Mumbai', 'Delhi'])  # Insert at position 1
df = df.assign(Bonus=5)                # Returns a new DataFrame

df.loc[len(df)] = ['New', 'City', 20, 80, 'B', True, 5]  # Add row at end
df = pd.concat([df1, df2], ignore_index=True)  # Combine DataFrames vertically

# 4. DELETING ROWS AND COLUMNS
df = df.drop(columns=['Age'])          # Delete column(s)
df = df.drop('Age', axis=1)             # axis=1 means columns
del df['Age']                          # Delete column
removed = df.pop('Marks')               # Delete column and return it as Series

df = df.drop(index=[0, 2])             # Delete rows by index label
df = df.drop(0, axis=0)                # axis=0 means rows (default)
df = df[df['Marks'] != 0]              # Delete rows based on condition
df = df.drop_duplicates()              # Remove duplicates; keeps first by default
df = df.reset_index(drop=True)          # Reset index after deletion
df.drop(columns=['Age'], inplace=True)  # Modify original DataFrame

# 5. IMPORT AND EXPORT CSV FILES
df = pd.read_csv('students.csv')       # Read CSV
df = pd.read_csv('students.csv', usecols=['Name', 'Marks'])  # Selected columns
df = pd.read_csv('students.csv', nrows=5)  # Read first 5 rows
df = pd.read_csv('students.csv', index_col='Name')  # Use column as index
df.to_csv('output.csv', index=False)   # Save CSV without row index
df.to_csv('output.csv')                # Default writes index too

# 6. DATAFRAME BASIC INFORMATION
df.head()                              # First 5 rows
df.head(10)                            # First 10 rows
df.tail()                              # Last 5 rows
df.tail(3)                             # Last 3 rows

df.shape                               # (rows, columns)
df.size                                # Total elements
df.ndim                                # Number of dimensions (DataFrame = 2)
df.empty                               # True if DataFrame has no elements
df.columns                             # Column labels
df.index                               # Row index labels
df.dtypes                              # Data type of each column
df.info()                              # Columns, non-null counts, dtypes
df.describe()                          # Statistical summary of numeric columns
df.values                              # Underlying NumPy array
df.axes                                # Row and column axes
df.T                                   # Transpose
df.memory_usage()                      # Memory usage of each column

# Attributes have no parentheses: shape, size, ndim, columns, index, dtypes, T.
# Methods use parentheses: head(), tail(), info(), describe().

# 7. MATHEMATICAL AND STATISTICAL FUNCTIONS
df.sum()
df.mean(numeric_only=True)
df.median(numeric_only=True)
df.mode()
df.min()
df.max()
df.abs()
df.round(2)
df.std(numeric_only=True)              # Standard deviation
df.var(numeric_only=True)              # Variance
df.corr(numeric_only=True)             # Correlation
df.cov(numeric_only=True)              # Covariance
df.quantile(0.5, numeric_only=True)    # 50th percentile
df.rank()
df.cumsum(numeric_only=True)           # Cumulative sum
df.cumprod(numeric_only=True)          # Cumulative product
df['City'].value_counts()              # Count occurrences
df['Marks'].rank()                     # Rank values in Marks column
df['Marks'].value_counts()             # Count each unique Marks value
df.min(numeric_only=True)              # Minimum numeric values
df.max(numeric_only=True)              # Maximum numeric values
df.corr(numeric_only=True)             # Correlation matrix
df.cov(numeric_only=True)              # Covariance matrix
df['Marks'].quantile(0.5)              # 50th percentile of Marks

# AXIS
df.sum(axis=0)                         # Column-wise result (down rows)
df.sum(axis=1)                         # Row-wise result (across columns)
# axis=0 -> operate down each column
# axis=1 -> operate across each row

# SORTING
df.sort_values(by='Marks')             # Ascending by default
df.sort_values(by='Marks', ascending=False)  # Descending
df.sort_values(by=['City', 'Marks'], ascending=[True, False])  # Multiple columns
df.sort_index()                        # Sort by row index
df['Marks'].rank()                     # Rank values

# 8. DATA EXTRACTION — RELATIONAL OPERATORS
df[df['Marks'] > 80]
df[df['Marks'] < 80]
df[df['Marks'] == 80]
df[df['Marks'] != 80]
df[df['Marks'] >= 80]
df[df['Marks'] <= 80]

mask = df['Marks'] > 80                # Boolean mask (True/False)
df[mask]                               # Filter rows

# LOGICAL OPERATORS
df[(df['Age'] > 20) & (df['Marks'] > 80)]  # AND
df[(df['Age'] > 20) | (df['Marks'] > 80)]  # OR
df[~(df['Marks'] > 80)]                # NOT
# Put each condition in parentheses.
# Use &, |, ~ for Pandas Series conditions, not Python and/or.

# OTHER FILTERING METHODS
df[df['City'].isin(['Pune', 'Mumbai'])]  # Match values from a list
df[df['Marks'].between(60, 90)]          # Inclusive range
df.query('Marks > 80')
df.query('Age > 20 and Marks > 80')

# 9. LOC AND ILOC INDEXERS
df.loc[0]                              # Row by index LABEL
df.loc[0, 'Name']                      # Cell by row and column labels
df.loc[[0, 2], ['Name', 'Marks']]      # Multiple labels
df.loc[0:2]                            # Label slice: endpoint INCLUDED
df.loc[df['Marks'] > 80]               # Boolean condition
df.loc[df['Marks'] > 80, 'Name']       # Conditional rows and selected column
df.loc[df['Marks'] > 80, 'Grade'] = 'A'  # Update selected values

df.iloc[0]                             # Row by integer POSITION
df.iloc[0, 1]                          # Cell by row/column positions
df.iloc[[0, 2], [0, 2]]                # Multiple positions
df.iloc[0:2]                           # Position slice: endpoint EXCLUDED

df.at[0, 'Name']                       # Fast single-cell access by labels
df.iat[0, 1]                           # Fast single-cell access by positions

# loc = label-based; iloc = integer-position-based.
# loc slice endpoint included; iloc slice endpoint excluded.
# loc supports Boolean masks; iloc selects integer positions.

# 10. GROUPBY FUNCTIONALITY
# Split–Apply–Combine: split into groups, apply function, combine results.
df.groupby('City')['Marks'].mean()     # Average marks per city
df.groupby('City')['Marks'].sum()      # Total marks per city
df.groupby('City')['Marks'].count()    # Non-missing Marks count per city
df.groupby(['City', 'Grade'])['Marks'].sum()  # Group by multiple columns
df.groupby('City')['Marks'].agg(['mean', 'max', 'count'])  # Multiple aggregations
df.groupby('City').size()              # Number of rows per group
df.groupby('City').size().reset_index(name='Count')  # Tidy DataFrame

grouped = df.groupby('City')
grouped.get_group('Pune')              # Select one group
grouped.apply(function)                # Apply function to each group
grouped['Marks'].transform('mean')     # Result aligned with original rows
grouped.filter(function)               # Keep groups satisfying condition

# 11. CREATING CHARTS FOR DATAFRAME
# Matplotlib import
import matplotlib.pyplot as plt

# LINE: trends across ordered index
df['Marks'].plot(kind='line', title='Marks Trend')
plt.show()

# BAR: compare values across categories
df.plot(kind='bar', x='Name', y='Marks', color='teal')
plt.show()

# HISTOGRAM: distribution / frequency spread of numeric data
df['Marks'].plot(kind='hist', bins=5)
plt.show()

# BOX PLOT: spread and outliers
df.boxplot(column='Marks')
plt.show()

# SCATTER: relationship between two numerical columns
df.plot(kind='scatter', x='Age', y='Marks')
plt.show()

# PIE CHART: shows each category's proportion of the whole
# set_index('Name') makes student names the index;
# selecting ['Marks'] plots the Marks Series as a pie chart.
df.set_index('Name')['Marks'].plot(
    kind='pie',
    autopct='%1.1f%%'
)
plt.show()

# CHART CUSTOMIZATION
df['Marks'].plot(
    kind='line',
    title='Student Marks',
    xlabel='Students',
    ylabel='Marks',
    figsize=(8, 5),                    # Size in inches
    color='red'
)
plt.show()
# legend= controls legend; colormap= controls colour map.
plt.savefig('chart.png')               # Save chart to image file

# 12. MISSING VALUES
# Missing values may be represented as NaN or None.
# Causes: failed joins, blank inputs, sensor dropouts, manual entry gaps.

# DETECT MISSING VALUES
df.isnull()                            # True where missing
df.isna()                              # Exact alias of isnull()
df.isnull().sum()                      # Count missing values per column
df.notnull().sum()                     # Count non-missing values per column

# PERCENTAGE OF MISSING VALUES
df.isna().sum() / len(df) * 100        # Percentage missing per column

# DELETE MISSING VALUES
df.dropna()                            # Delete rows with ANY missing value (default)
df.dropna(axis=0)                      # Delete rows
df.dropna(axis=1)                      # Delete columns
df.dropna(thresh=3)                    # Keep rows with at least 3 valid values
df.dropna(subset=['Marks'])            # Delete rows if Marks is missing
df.dropna(how='any')                   # Delete if ANY value is missing (default)
df.dropna(how='all')                   # Delete only if ALL values are missing

# FILL / IMPUTE MISSING VALUES
df.fillna(0)                           # Replace missing values with 0
df.fillna('Unknown')                   # Replace missing values with text

df['Age'] = df['Age'].fillna(df['Age'].mean())       # Mean
df['Marks'] = df['Marks'].fillna(df['Marks'].median())  # Median
df['City'] = df['City'].fillna(df['City'].mode()[0]) # Mode; [0] selects first mode

df.ffill()                             # Forward fill: previous valid value
df.bfill()                             # Backward fill: next valid value
df.interpolate()                       # Estimate using surrounding values


# ### pivot()
# Rearranges a DataFrame into a wider table.

# **Syntax:**
# ```python
# df.pivot(index="row", columns="column", values="data")
# ```

# - `index` → Rows
# - `columns` → New columns
# - `values` → Data inside the table

# **Example:**
# ```python
# pivot = df.pivot(index="month", columns="year", values="passengers")
# ```

# **Note:** Pivot rearranges data; it does not calculate sum or mean. Duplicate index-column combinations cause an error.

# 13. IMPORTANT DIFFERENCES — EXAM TRAPS
# Series = 1D; DataFrame = 2D.
# df.shape is an attribute; df.head() is a method.
# axis=0 -> column-wise result; axis=1 -> row-wise result.
# dropna() defaults to axis=0 and how='any'.
# dropna(axis=1) removes columns.
# dropna(how='all') removes only fully-missing rows/columns.
# loc uses labels; iloc uses integer positions.
# loc slicing includes endpoint; iloc slicing excludes endpoint.
# groupby follows Split–Apply–Combine.
# transform keeps output aligned to original rows.
# Bar compares categories; histogram shows numeric distribution.
# Box plot shows spread/outliers; scatter shows relationship.
# isnull() and isna() are equivalent.
# ffill uses previous value; bfill uses next value.
# fillna replaces missing values; dropna deletes rows/columns.

# 14. QUICK REVISION — MOST USED SYNTAX
# Create DataFrame:       pd.DataFrame(data)
# Read CSV:               pd.read_csv('file.csv')
# Write CSV:              df.to_csv('file.csv', index=False)
# First rows:             df.head()
# Dimensions:             df.shape
# Summary:                df.info()
# Statistics:             df.describe()
# Add column:             df['New'] = values
# Delete column:          df.drop(columns=['Column'])
# Filter rows:            df[df['Marks'] > 80]
# Select by label:        df.loc[row_label, column_label]
# Select by position:     df.iloc[row_position, column_position]
# Group data:             df.groupby('Column')['NumericColumn'].mean()
# Sort data:              df.sort_values(by='Column')
# Detect missing:         df.isnull().sum()
# Delete missing:         df.dropna()
# Fill missing:           df.fillna(value)
# Plot:                   df['Column'].plot(kind='line')
# Display plot:           plt.show()
