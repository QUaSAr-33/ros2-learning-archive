from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    synth_arg = DeclareLaunchArgument('synthetic', default_value='false')
    gui_arg = DeclareLaunchArgument('gui', default_value='false')

    return LaunchDescription([
        synth_arg,
        gui_arg,
        Node(
            package='fire_detection_system',
            executable='webcam_node',
            name='webcam_node',
            parameters=[{'synthetic': LaunchConfiguration('synthetic')}],
            output='screen',
        ),
        Node(
            package='fire_detection_system',
            executable='fire_detection_node',
            name='fire_detection_node',
            output='screen',
        ),
        Node(
            package='fire_detection_system',
            executable='decision_node',
            name='decision_node',
            output='screen',
        ),
        Node(
            package='fire_detection_system',
            executable='arduino_serial_node',
            name='arduino_serial_node',
            output='screen',
        ),
        Node(
            package='fire_detection_system',
            executable='visualization_node',
            name='visualization_node',
            parameters=[{'visualize': LaunchConfiguration('gui')}],
            output='screen',
        ),
    ])
