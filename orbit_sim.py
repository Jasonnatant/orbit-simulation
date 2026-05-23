import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Planet position
x = 5
y = 0

# Velocity
vx = 0
vy = 0.9

# Time step
dt = 0.05

# Store orbit path
trail_x = []
trail_y = []

fig, ax = plt.subplots()

planet, = ax.plot([], [], 'bo', markersize=8)
trail, = ax.plot([], [], linewidth=1)

sun = plt.Circle((0, 0), 0.3)
ax.add_patch(sun)

ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)

def update(frame):
    global x, y, vx, vy

    # Distance from center
    r = np.sqrt(x**2 + y**2)

    # Gravity strength
    force = -1 / (r**2)

    # Acceleration
    ax_force = force * (x / r)
    ay_force = force * (y / r)

    # Update velocity
    vx += ax_force * dt
    vy += ay_force * dt

    # Update position
    x += vx * dt
    y += vy * dt

    # Store trail
    trail_x.append(x)
    trail_y.append(y)

    # Update visuals
    planet.set_data([x], [y])
    trail.set_data(trail_x, trail_y)

    return planet, trail

animation = FuncAnimation(fig, update, frames=1000, interval=20)

plt.title("Orbit Simulation")
plt.grid()

plt.show()