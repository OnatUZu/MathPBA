import numpy as np
import matplotlib.pyplot as plt


def revenue(x):
    return (60 + 15*x)*(2 - 0.25*x)


x = np.linspace(-5, 10, 400)
y = revenue(x)


R_max = revenue(2)  
half_R = R_max / 2

x_half_1 = 2 + 3*np.sqrt(2)
x_half_2 = 2 - 3*np.sqrt(2)
p_half_1 = 2 - 0.25*x_half_1
p_half_2 = 2 - 0.25*x_half_2


plt.figure(figsize=(8,6))
plt.plot(x, y, label='Revenue R(x)', color='blue')


plt.axhline(half_R, color='red', linestyle='--', label='Half Max Revenue')


plt.scatter([x_half_1, x_half_2], [half_R, half_R], color='green', zorder=5)
plt.text(x_half_1, half_R + 5, f'${half_R:.2f}', color='green')
plt.text(x_half_2, half_R + 5, f'${half_R:.2f}', color='green')

# Mark the maximum
plt.scatter(2, R_max, color='orange', zorder=5)
plt.text(2, R_max + 5, f'Max ${R_max:.2f}', color='orange')

plt.xlabel('x (price change steps)')
plt.ylabel('Revenue')
plt.title('Revenue vs Price Changes')
plt.legend()
plt.grid(True)
plt.show()
