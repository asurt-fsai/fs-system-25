#!/bin/bash

# Setup CAN interface
sudo ip link set can0 down
sudo ip link set can0 type can bitrate 500000
sudo ip link set can0 up

# Launch supervisor in another terminal
gnome-terminal -- bash -c "
cd ~/FS-System-25/Full-System
source install/setup.bash
ros2 launch supervisor supervisor_launch.py
exec bash
"


# Launch ros_can in new terminal
gnome-terminal -- bash -c "
cd ~/ros_can
source install/setup.bash
ros2 launch ros_can ros_can.launch.py
exec bash
"


# Launch Velodyne in another terminal
gnome-terminal -- bash -c "
cd ~/velodyne_Ws
source install/setup.bash
ros2 launch velodyne velodyne-all-nodes-VLP32C-launch.py
exec bash
"

# Setup ZED2 wrapper in another terminal
gnome-terminal -- bash -c "
cd ~/zed2-wrapper
source install/setup.bash
ros2 launch zed_wrapper zed_camera.launch.py camera_model:=zed2i
exec bash
"




