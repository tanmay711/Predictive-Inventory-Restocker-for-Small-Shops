import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10,12,8,15,11]

plt.plot(x,y)
plt.title("Test Plot")
plt.show(block=True)
