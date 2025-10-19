import matplotlib.pyplot as plt

# Read numbers from file
values = []
with open("Energy.txt", "r") as file:
    for line in file:
        line = line.strip()
        if line:  # ignore empty lines
            values.append(float(line))

# Generate x-axis as time slots
time_slots = list(range(1, len(values) + 1))

# Plot
plt.figure(figsize=(12, 6))
plt.plot(time_slots, values, marker='o', linestyle='-', linewidth=1, color="orange")
plt.title("Energy consumption per Time Slot")
plt.xlabel("Time Slot")
plt.ylabel("Energy consumption")
plt.grid(True)
plt.tight_layout()
plt.show()
