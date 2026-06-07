import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression

np.random.seed(42)

X = np.linspace(5, 50, 50).reshape(-1,1)
y = (X.flatten() > 25).astype(int)

model = LogisticRegression()
model.fit(X,y)

X_test = np.linspace(5,50,300).reshape(-1,1)
y_prob = model.predict_proba(X_test)[:,1]

plt.figure(figsize=(8,5))
plt.scatter(X,y,color='orange',label='Actual Test Data')
plt.plot(X_test,y_prob,color='green',linewidth=2,
         label='Logistic Regression Curve')
plt.axhline(y=0.5,color='gray',linestyle='--',
            label='Decision Boundary (0.5)')

plt.title("Logistic Regression: High Usage Probability vs Duration")
plt.xlabel("Available Duration")
plt.ylabel("Probability of High Usage")
plt.legend()
plt.grid(True)

plt.show()