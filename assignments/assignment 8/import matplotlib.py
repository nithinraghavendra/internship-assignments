import matplotlib.pyplot as plt

# Sample dataset (you can replace with your own)
categories = ['A', 'B', 'C', 'D']
values = [20, 35, 25, 20]

# 1. Bar Chart
plt.figure()
plt.bar(categories, values)
plt.title("Bar Chart")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.show()

# 2. Pie Chart
plt.figure()
plt.pie(values, labels=categories, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()

# 3. Histogram
data = [10, 20, 20, 30, 30, 30, 40, 50, 60, 60]

plt.figure()
plt.hist(data)
plt.title("Histogram")
plt.xlabel("Value Range")
plt.ylabel("Frequency")
plt.show()