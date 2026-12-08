from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='ledcontrol', executable='node1', name='int16_publisher', output='screen'),
        Node(package='ledcontrol', executable='node2', name='int_processor', output='screen'),
        Node(package='ledcontrol', executable='node3', name='int_subscriber', output='screen'),
    ])
