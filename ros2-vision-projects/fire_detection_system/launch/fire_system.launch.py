from launch import LaunchDescription
from launch_ros.actions import Node
def generate_launch_description():
    return LaunchDescription([
        Node(
            package='fire_detection_system',
            executable='webcam_node',
            name='webcam_node',
            prefix='xterm -hold -e',
            output='screen'
        ),
        Node(
            package='fire_detection_system',
            executable='fire_detection_node',
            name='fire_detection_node',
            prefix='xterm -hold -e',
            output='screen'
        ),
        Node(
            package='fire_detection_system',
            executable='decision_node',
            name='decision_node',
            prefix='xterm -hold -e',
            output='screen'
        ),
        Node(
            package='fire_detection_system',
            executable='arduino_serial_node',
            name='arduino_serial_node',
            prefix='xterm -hold -e',
            output='screen'
        ),
        Node(
            package='fire_detection_system',
            executable='visualization_node',
            name='visualization_node',
            prefix='xterm -hold -e',
            output='screen'
        )



    ])
