import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    urdf_file = os.path.join(get_package_share_directory('gazebo_basics'), 'urdf', 'robot.urdf')
    with open(urdf_file, 'r') as fp:
        robot_desc = fp.read()

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_desc}],
            output='screen',
        ),
        Node(
            package='gazebo_basics',
            executable='simple_bot_driver',
            name='simple_bot_driver',
            output='screen',
        ),
    ])
