import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np

data = {
    "name" : ["alice","bob","charlie"],
    "age" : [25,10,40],
    "city" : ["new york","los angeles","chicago"],
    "salary" : [50000,20000,70000]
}

plt.figure(figsize=(10,6))
df = pd.DataFrame(data)
plt.plot(df["name"], df["salary"], marker='o', color='skyblue')
plt.title("Salary of Employees")
plt.xlabel("Name")
plt.ylabel("Salary")
plt.show()
