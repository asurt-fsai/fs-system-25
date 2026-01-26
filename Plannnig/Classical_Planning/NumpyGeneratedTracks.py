import numpy as np
import matplotlib.pyplot as plt

def generate_straight_track(length=50, num_cones_per_side=10, track_width=3):
    """Generate left and right cones for a straight track along the y-axis."""
    y_values = np.linspace(0, length, num_cones_per_side)
    left_x = -track_width / 2
    right_x = track_width / 2
    left_cones = np.column_stack([np.full_like(y_values, left_x), y_values])
    right_cones = np.column_stack([np.full_like(y_values, right_x), y_values])
    return left_cones, right_cones

def generate_circular_track(radius=10, num_cones_per_side=5, track_width=3, angle_start=0, angle_end=np.pi/2):
    """Generate left and right cones for a circular track."""
    angles = np.linspace(angle_start, angle_end, num_cones_per_side)
    left_radius = radius - track_width / 2
    right_radius = radius + track_width / 2
    left_cones = np.column_stack([left_radius * np.cos(angles), left_radius * np.sin(angles)])
    right_cones = np.column_stack([right_radius * np.cos(angles), right_radius * np.sin(angles)])
    return left_cones, right_cones

def generate_90_degree_turn(radius=15, num_cones_per_side=10, track_width=3):
    """Generate a 90-degree left turn starting from (0,0) heading east."""
    angles = np.linspace(-np.pi/2, 0, num_cones_per_side)  # From -90 degrees (south) to 0 (east)
    left_radius = radius - track_width / 2
    right_radius = radius + track_width / 2
    
    # Calculate positions (rotated to start at (0,0) heading east)
    left_cones = np.column_stack([left_radius * np.cos(angles), left_radius * (1 + np.sin(angles)) + 3]) # Karim added + 3 to get correct output
    right_cones = np.column_stack([right_radius * np.cos(angles), right_radius * (1 + np.sin(angles))])
    return left_cones, right_cones

