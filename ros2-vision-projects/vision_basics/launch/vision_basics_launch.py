from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('synthetic', default_value='false'),
        DeclareLaunchArgument('gui', default_value='false'),
        Node(
            package='vision_basics',
            executable='camera_node',
            name='vision_basics_camera',
            parameters=[{'synthetic': LaunchConfiguration('synthetic')}],
            output='screen',
        ),
        Node(
            package='vision_basics',
            executable='image_viewer',
            name='image_viewer',
            parameters=[{'visualize': LaunchConfiguration('gui')}],
            output='screen',
        ),
    ])
