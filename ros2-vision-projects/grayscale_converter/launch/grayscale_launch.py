from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='grayscale_converter',
            executable='grayscale_node',
            name='grayscale_converter',
            output='screen'
        )
    ])