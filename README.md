# ROS 2 Learning Archive

Consolidated archive of early ROS 2 Jazzy learning and prototype repositories originally developed separately under `QUaSAr-33`, fixed to build and launch cleanly in one workspace.

## Included Packages (`16` Total)

| Folder | Package | Summary |
|---|---|---|
| `ros2-balancing-platform/balancing_platform/` | `balancing_platform` | Early 5-node red-ball tracking & PD servo serial controller (`balancing_platform.launch.py`; active 7-package evolution lives in `ros2-robotics-workspace/src/ball_balancer`) |
| `ros2-balancing-platform/adaptive_suspension/` | `suspension_control`, `suspension_simulation` | 2-node quarter-car ODE simulator & discrete PID controller (`suspension_launch.py`) |
| `ros2-vision-projects/` | `vision_basics` | Basic webcam/synthetic camera frame viewer (`vision_basics_launch.py`) |
| `ros2-vision-projects/` | `grayscale_converter` | Camera + mono8 grayscale converter (`grayscale_launch.py`) |
| `ros2-vision-projects/` | `blue_rectangle` | Blue contour & rotation tracker (`blue_rectangle_launch.py`) |
| `ros2-vision-projects/` | `fire_detection_system` | HSV fire detector, logger & Arduino serial alarm (`fire_system.launch.py`) |
| `ros2-vision-projects/` | `gesture_servo` | Red centroid tracker & servo tilt controller (`gesture_servo_launch.py`) |
| `ros2-vision-projects/` | `ledcontrol` | 3-node integer parity LED state pipeline (`ledcontrol_launch.py`) |
| `ros2-simple-bot/` | `gazebo_basics` | Simple URDF + differential drive odometry broadcaster (`gazebo_basics.launch.py`) |
| `ros2-core-concepts/` | `basic_pubsub`, `exercise1`, `py_pubsub`, `threenodes` | Minimal ROS 2 publisher/subscriber & timer exercises |
| `ROS2-Jazzy-Learning/` | `my_first_pkg`, `test_pkg` | Initial ROS 2 Jazzy C++/Python learning nodes & GTest publisher suite |

## Build & Verify

```bash
source /opt/ros/jazzy/setup.bash
colcon build
source install/setup.bash
colcon test --packages-select test_pkg
colcon test-result --verbose
```

Active, production-upgraded ROS 2 packages live in `ros2-robotics-workspace` and `ros2-esp32-bridge`.
