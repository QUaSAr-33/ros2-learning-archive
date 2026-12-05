from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_first_pkg',
            executable='talker',
            name='talker_node'
        ),
        Node(
            package='my_first_pkg',
            executable='listener',
            name='listener_node'
        )
    ])
