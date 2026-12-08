from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('synthetic', default_value='false'),
        DeclareLaunchArgument('gui', default_value='false'),
        Node(
            package='grayscale_converter',
            executable='camera_node',
            name='grayscale_camera_node',
            parameters=[{'synthetic': LaunchConfiguration('synthetic')}],
            output='screen',
        ),
        Node(
            package='grayscale_converter',
            executable='grayscale_node',
            name='grayscale_converter',
            parameters=[{'visualize': LaunchConfiguration('gui')}],
            output='screen',
        ),
    ])
