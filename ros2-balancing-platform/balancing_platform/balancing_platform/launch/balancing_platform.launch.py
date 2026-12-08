from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    synth_arg = DeclareLaunchArgument('synthetic', default_value='false')
    return LaunchDescription([
        synth_arg,
        Node(
            package='balancing_platform',
            executable='camera',
            name='balancing_camera',
            parameters=[{'synthetic': LaunchConfiguration('synthetic')}],
            output='screen',
        ),
        Node(package='balancing_platform', executable='image', name='image_node', output='screen'),
        Node(package='balancing_platform', executable='position', name='position_node', output='screen'),
        Node(package='balancing_platform', executable='controller', name='controller_node', output='screen'),
        Node(package='balancing_platform', executable='serial', name='serial_node', output='screen'),
    ])
