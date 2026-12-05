from launch import LaunchDescription
from launch.actions import ExecuteProcess

def generate_launch_description():
    return LaunchDescription([
        ExecuteProcess(
            cmd=['ros2', 'run', 'gesture_servo', 'node1'],
            output='screen'
        ),
        ExecuteProcess(
            cmd=['ros2', 'run', 'gesture_servo', 'node2'],
            output='screen'
        ),
        ExecuteProcess(
            cmd=['ros2', 'run', 'gesture_servo', 'node3'],
            output='screen'
        ),
    ])