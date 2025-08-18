#!/bin/bash



# Source setup
source install/setup.bash

# Launch nodes sequentially (each in a new terminal window)
gnome-terminal -- bash -c "ros2 launch mrpython_pcl lidar.launch.xml; exec bash"
gnome-terminal -- bash -c "ros2 launch smoreo smoreo.launch.xml; exec bash"
gnome-terminal -- bash -c "ros2 launch yolov8 yolov8_launch.launch.xml; exec bash"
gnome-terminal -- bash -c "ros2 launch smornn smornn.launch.py; exec bash"

