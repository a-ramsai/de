# Q3:
# A) Implement Basic Plots for Data Exploration (Iris Dataset):
# 1. Generate box plot for all predictors
# 2. Generate box plot for a specific feature
# 3. Generate histogram for a specific feature
# 4. Generate scatter plot (petal length vs sepal length)

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("iris.csv")

# 1. Box plot for all predictors
sns.boxplot(data=df[['sepal length','sepal width','petal length','petal width']])
plt.show()

# 2. Box plot for specific feature
sns.boxplot(x='class', y='sepal length', data=df)
plt.show()

# 3. Histogram for specific feature
sns.histplot(x='sepal length', data=df)
plt.show()

# 4. Scatter plot
sns.scatterplot(x='petal length', y='sepal length', data=df)
plt.show()


# ------------------------------------------------------

# Q3:
# B) Feature Extraction using Linear Discriminant Analysis (LDA)

from sklearn import datasets
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

# Load dataset
iris = datasets.load_iris()
X = iris.data
y = iris.target

# Apply LDA
lda = LinearDiscriminantAnalysis(n_components=2)
X_lda = lda.fit(X, y).transform(X)

# Plot result
plt.scatter(X_lda[:,0], X_lda[:,1], c=y)
plt.xlabel("LD1")
plt.ylabel("LD2")
plt.show()