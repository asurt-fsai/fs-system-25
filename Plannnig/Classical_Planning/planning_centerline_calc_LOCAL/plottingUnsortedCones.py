import matplotlib.pyplot as plt
import numpy as np
import re

# Preprocessing function to extract arrays from input lines
def preprocess_input(input_data):
    # Use regex to find all lines with arrays like [x, y, z]
    pattern = r'\[([\d\.\-\s,]+)\]'
    arrays = []
    for line in input_data.strip().split('\n'):
        match = re.search(pattern, line)
        if match:
            # Extract the array string, remove whitespace, and convert to list of floats
            array_str = match.group(1)
            array = [float(x) for x in array_str.split(',')]
            arrays.append(array)
    return np.array(arrays)

# Example input data (replace with file reading if needed)
input_data = """
[4.86, -2.89,1]
[planning_centerline_calc_node-1] [9.55, -1.07,1]
[planning_centerline_calc_node-1] [12.52, -0.76,1]
[planning_centerline_calc_node-1] [14.71, -2.78,1]
[planning_centerline_calc_node-1] [16.43, -6.28,1]
[planning_centerline_calc_node-1] [20.08, -11.94,1]
[planning_centerline_calc_node-1] [24.05, -14.80,1]
[planning_centerline_calc_node-1] [28.02, -17.66,1]
[planning_centerline_calc_node-1] [31.99, -20.52,1]
[planning_centerline_calc_node-1] [35.96, -23.38,1]
[planning_centerline_calc_node-1] [39.93, -26.24,1]
[planning_centerline_calc_node-1] [43.90, -29.10,1]
[planning_centerline_calc_node-1] [47.87, -31.96,1]
[planning_centerline_calc_node-1] [51.84, -34.82,1]
[planning_centerline_calc_node-1] [55.81, -37.68,1]
[planning_centerline_calc_node-1] [59.78, -40.54,1]
[planning_centerline_calc_node-1] [63.75, -43.40,1]
[planning_centerline_calc_node-1] [67.71, -46.26,1]
[planning_centerline_calc_node-1] [71.68, -49.12,1]
[planning_centerline_calc_node-1] [75.65, -51.98,1]
[planning_centerline_calc_node-1] [79.62, -54.84,1]
[planning_centerline_calc_node-1] [85.39, -44.68,1]
[planning_centerline_calc_node-1] [81.83, -41.17,1]
[planning_centerline_calc_node-1] [78.29, -37.76,1]
[planning_centerline_calc_node-1] [74.75, -34.34,1]
[planning_centerline_calc_node-1] [71.22, -30.93,1]
[planning_centerline_calc_node-1] [68.20, -27.50,1]
[planning_centerline_calc_node-1] [65.10, -23.66,1]
[planning_centerline_calc_node-1] [62.00, -19.82,1]
[planning_centerline_calc_node-1] [58.89, -15.98,1]
[planning_centerline_calc_node-1] [55.79, -12.14,1]
[planning_centerline_calc_node-1] [52.69, -8.30,1]
[planning_centerline_calc_node-1] [49.45, -4.35,1]
[planning_centerline_calc_node-1] [44.69, -0.71,1]
[planning_centerline_calc_node-1] [39.87, 1.01,1]
[planning_centerline_calc_node-1] [37.12, 2.60,1]
[planning_centerline_calc_node-1] [34.84, 6.69,1]
[planning_centerline_calc_node-1] [32.21, 10.89,1]
[planning_centerline_calc_node-1] [29.59, 15.09,1]
[planning_centerline_calc_node-1] [26.08, 19.84,1]
[planning_centerline_calc_node-1] [4.00, -0.03,2]
[planning_centerline_calc_node-1] [8.68, 1.80,2]
[planning_centerline_calc_node-1] [13.37, 2.11,2]
[planning_centerline_calc_node-1] [17.04, -1.00,2]
[planning_centerline_calc_node-1] [19.21, -5.43,2]
[planning_centerline_calc_node-1] [21.73, -9.48,2]
[planning_centerline_calc_node-1] [25.70, -12.34,2]
[planning_centerline_calc_node-1] [29.67, -15.20,2]
[planning_centerline_calc_node-1] [33.64, -18.06,2]
[planning_centerline_calc_node-1] [37.61, -20.92,2]
[planning_centerline_calc_node-1] [41.58, -23.78,2]
[planning_centerline_calc_node-1] [45.55, -26.64,2]
[planning_centerline_calc_node-1] [49.52, -29.50,2]
[planning_centerline_calc_node-1] [53.49, -32.36,2]
[planning_centerline_calc_node-1] [57.46, -35.22,2]
[planning_centerline_calc_node-1] [61.43, -38.08,2]
[planning_centerline_calc_node-1] [65.40, -40.94,2]
[planning_centerline_calc_node-1] [69.36, -43.80,2]
[planning_centerline_calc_node-1] [73.33, -46.66,2]
[planning_centerline_calc_node-1] [77.30, -49.52,2]
[planning_centerline_calc_node-1] [81.27, -52.38,2]
[planning_centerline_calc_node-1] [83.36, -46.81,2]
[planning_centerline_calc_node-1] [79.85, -43.36,2]
[planning_centerline_calc_node-1] [76.32, -39.95,2]
[planning_centerline_calc_node-1] [72.78, -36.53,2]
[planning_centerline_calc_node-1] [69.24, -33.12,2]
[planning_centerline_calc_node-1] [65.98, -29.42,2]
[planning_centerline_calc_node-1] [62.88, -25.58,2]
[planning_centerline_calc_node-1] [59.78, -21.74,2]
[planning_centerline_calc_node-1] [56.67, -17.90,2]
[planning_centerline_calc_node-1] [53.57, -14.06,2]
[planning_centerline_calc_node-1] [50.47, -10.22,2]
[planning_centerline_calc_node-1] [47.32, -6.38,2]
[planning_centerline_calc_node-1] [43.54, -3.45,2]
[planning_centerline_calc_node-1] [38.92, -1.82,2]
[planning_centerline_calc_node-1] [34.85, 0.74,2]
[planning_centerline_calc_node-1] [32.41, 5.06,2]
[planning_centerline_calc_node-1] [29.78, 9.27,2]
[planning_centerline_calc_node-1] [27.16, 13.47,2]
[planning_centerline_calc_node-1] [24.31, 17.47,2]
[planning_centerline_calc_node-1] [19.94, 19.54,2]
"""

# Preprocess the input to get the cone arrays
all_cones = preprocess_input(input_data)

# Indices of cones NOT taken into consideration
unused_indices_adj_yellow = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]
unused_indices_adj_blue = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80]


unused_indices_due_end_config_yellow = [43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80]
unused_indices_due_end_config_blue = []

# Debug printout for cone info and unused cones
print("[DEBUG] Total cones inputted to sorting:", len(all_cones))
print("[planning_centerline_calc_node-1] [DEBUG] Cone positions and types:")
for i, cone in enumerate(all_cones):
    print(f"[planning_centerline_calc_node-1]   {i}: (x={cone[0]}, y={cone[1]}, type={int(cone[2])})")

# print("[planning_centerline_calc_node-1] [DEBUG] Cones NOT taken into consideration by sorting:")
# for i in unused_indices_due_to_adj:
#     cone = all_cones[i]
#     print(f"[planning_centerline_calc_node-1]   {i}: (x={cone[0]}, y={cone[1]}, type={int(cone[2])})")

# Plot all cones
plt.figure(figsize=(8, 6))
for i, cone in enumerate(all_cones):
    color = 'y' if cone[2] == 1 else 'b'
    plt.scatter(cone[0], cone[1], c=color, s=60, label=f'Type {int(cone[2])}' if i == 0 else "")

# Highlight unused cones
# for idx, i in enumerate(unused_indices_adj_yellow):
#     cone = all_cones[i]
#     plt.scatter(cone[0], cone[1], c='purple', s=120, marker='x', label='Unused_Yellow_Adj' if idx == 0 else "")
#     plt.text(cone[0], cone[1], str(i), color='r', fontsize=10)

# for idx, i in enumerate(unused_indices_adj_blue):
#     cone = all_cones[i]
#     plt.scatter(cone[0], cone[1], c='r', s=120, marker='x', label='Unused_Blue_Adj' if idx == 0 else "")
#     plt.text(cone[0], cone[1], str(i), color='r', fontsize=10)

for idx, i in enumerate(unused_indices_due_end_config_yellow):
    cone = all_cones[i]
    plt.scatter(cone[0], cone[1], c='g', s=120, marker='x', label='Unused_Yellow_End' if idx == 0 else "")
    plt.text(cone[0], cone[1], str(i), color='r', fontsize=10)

for idx, i in enumerate(unused_indices_due_end_config_yellow):
    cone = all_cones[i]
    plt.scatter(cone[0], cone[1], c='black', s=120, marker='x', label='Unused_Blue_End' if idx == 0 else "")
    plt.text(cone[0], cone[1], str(i), color='r', fontsize=10)


plt.xlabel('X')
plt.ylabel('Y')
plt.title('Cones and Unused Cones (Red X)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
