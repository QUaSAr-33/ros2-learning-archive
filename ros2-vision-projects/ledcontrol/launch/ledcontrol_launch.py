from launch import LaunchDescription
from launch.actions import ExecuteProcess

def generate_launch_description():
    return LaunchDescription([
        ExecuteProcess(
            cmd=['gnome-terminal', '--', 'bash', '-c', 'ros2 run ledcontrol node1; exec bash'],
            output='screen'
        ),
        ExecuteProcess(
            cmd=['gnome-terminal', '--', 'bash', '-c', 'ros2 run ledcontrol node2; exec bash'],
            output='screen'
        ),
        ExecuteProcess(
            cmd=['gnome-terminal', '--', 'bash', '-c', 'ros2 run ledcontrol node3; exec bash'],
            output='screen'
        )
    ])

'''from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='ledcontrol',
            executable='node1',
            output='screen'
        ),
        Node(
            package='ledcontrol',
            executable='node2',
            output='screen'
        ),
        Node(
            package='ledcontrol',
            executable='node3',
            output='screen'
        )
    ])'''