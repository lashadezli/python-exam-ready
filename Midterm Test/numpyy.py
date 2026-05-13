import numpy as np
import matplotlib.pyplot as plt

x = np.arange(-2,2,0.001)
f = 11*x**2-7*x+9
h = 15*x-2
g = f -h

fig, (ax1,ax2,ax3) = plt.subplots(1,3 , figsize =(15,5))
ax1.plot(x,f, color ='red')
ax1.set_title("f")
ax1.set_xlabel("X variable")
ax1.set_ylabel("f")

ax2.plot(x,h, color ='blue')
ax2.set_title("h")
ax2.set_xlabel("X variable")
ax2.set_ylabel("h")


ax3.plot(x,g, color ='yellow')
ax3.set_title("difference")
ax3.set_xlabel("X variable")
ax3.set_ylabel("g")

plt.tight_layout()
plt.show()