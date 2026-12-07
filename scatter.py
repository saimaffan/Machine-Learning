import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

data = {'x': np.random.randn(100), 'y': np.random.randn(100)}
df = pd.DataFrame(data) 
plt.scatter(df['x'], df['y'])
plt.xlabel('x')
plt.ylabel('y')
plt.title('Scatter Plot')
plt.show()