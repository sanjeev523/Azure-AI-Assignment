import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

np.random.seed(42)

X = np.random.uniform(1,24,100).reshape(-1,1)
y = 14*X.flatten() + 57 + np.random.normal(0,30,100)

model = LinearRegression()
model.fit(X,y)

plt.figure(figsize=(8,5))
plt.scatter(X,y,color='blue',label='Data Points')
plt.plot(X,model.predict(X),color='red',label='Regression Line')

plt.title("Linear Regression: Power Max vs Available Duration")
plt.xlabel("Available Duration (hours)")
plt.ylabel("Power Max (kW)")
plt.legend()
plt.grid(True)

plt.show()