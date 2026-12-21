import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans

df = pd.read_csv("students.csv")
print(df.head())
print(df["passed"].value_counts())

# regression: predict a number
X = df[["hours_studied"]]
y = df["final_marks"]
reg = LinearRegression().fit(X, y)
print(reg.intercept_, reg.coef_[0])
new = pd.DataFrame({"hours_studied": [6.0]})
print(reg.predict(new))

# classification: predict a category
yc = df["passed"]
log = LogisticRegression().fit(X, yc)
ask = pd.DataFrame({"hours_studied": [2.0, 4.0, 6.0]})
print(log.classes_)
print(log.predict_proba(ask))

X2 = df[["hours_studied", "attendance_pct"]]

# one question only
tree = DecisionTreeClassifier(max_depth=1, random_state=0)
tree.fit(X2, yc)
print(export_text(tree,
    feature_names=list(X2.columns)))
print(tree.score(X2, yc))

# let it grow as far as it likes
deep = DecisionTreeClassifier(random_state=0).fit(X2, yc)
print(deep.get_depth(), deep.get_n_leaves(),
      deep.score(X2, yc))

# many trees voting
forest = RandomForestClassifier(n_estimators=100,
    random_state=0).fit(X2, yc)
print(forest.score(X2, yc))

# clustering: no labels used
km = KMeans(n_clusters=3, n_init=10,
    random_state=0).fit(X2)
df["cluster"] = km.labels_
cols = ["hours_studied", "attendance_pct",
    "final_marks"]
print(df.groupby("cluster")[cols].mean().round(1))
print(df["cluster"].value_counts())
