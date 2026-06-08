import pandas
import matplotlib.pyplot as mat
import numpy
import seaborn

ds = pandas.read_csv("USA_Housing.csv")

print(ds.head(5))
print(ds.info())
print(ds.describe())
print(ds.columns)

seaborn.pairplot(ds.select_dtypes(include=[numpy.number]))
mat.show()

seaborn.heatmap(ds.select_dtypes(include=[numpy.number]).corr(), annot=True)
mat.show()