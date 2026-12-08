from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    synth_arg = DeclareLaunchArgument('synthetic', default_value='false')
    gui_arg = DeclareLaunchArgument('gui', default_value='false')
    serial_arg = DeclareLaunchArgument('serial_enabled', default_value='false')

    return LaunchDescription([
        synth_arg,
        gui_arg,
        serial_arg,
        Node(
            package='gesture_servo',
            executable='camera',
            name='gesture_camera_node',
            parameters=[{'synthetic': LaunchConfiguration('synthetic')}],
            output='screen',
        ),
        Node(
            package='gesture_servo',
            executable='node1',
            name='red_filter_node',
            parameters=[{'visualize': LaunchConfiguration('gui')}],
            output='screen',
        ),
        Node(
            package='gesture_servo',
            executable='node2',
            name='centroid_node',
            parameters=[{'visualize': LaunchConfiguration('gui')}],
            output='screen',
        ),
        Node(
            package='gesture_servo',
            executable='node3',
            name='action_node',
            parameters=[{'serial_enabled': LaunchConfiguration('serial_enabled')}],
            output='screen',
        ),
    ])
