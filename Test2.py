import matplotlib.pyplot as plt

# Create 2 subplots (1 row, 2 columns)
fig, axs = plt.subplots(1, 2)

# First plot
axs[0].plot([1, 2, 3], [1, 4, 9])
axs[0].set_title("Plot 1")

# Second plot
axs[1].plot([1, 2, 3], [2, 3, 5])
axs[1].set_title("Plot 2")

# Display both
plt.tight_layout()
plt.show()
