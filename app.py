import pandas as pd
import numpy as np

DataFrame = pd.read_csv('.learn/assets/us_baby_names_right.csv')
a = DataFrame.groupby('Name')
b = a.sum()
c = len(b)
print(c)