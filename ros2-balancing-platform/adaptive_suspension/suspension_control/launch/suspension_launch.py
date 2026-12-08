from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='suspension_simulation', executable='simulator', name='suspension_simulator', output='screen'),
        Node(package='suspension_control', executable='controller', name='suspension_controller', output='screen'),
    ])
