from sklearn.tree import DecisionTreeClassifier
import joblib

X = [
    [1,0,0,0],  # Node
    [1,0,0,1],  # Node + Docker
    [0,1,0,0],  # Python
    [0,1,0,1],  # Python + Docker
    [0,0,1,0],  # Java
]

y = ["node", "node", "python", "python", "java"]

model = DecisionTreeClassifier()
model.fit(X,y)

joblib.dump(model, "model.pkl")
print("model trained & saved")