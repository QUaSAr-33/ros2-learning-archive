from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    ld = LaunchDescription()

    publisher_node = Node(
        package='test_pkg',
        executable='minimal_publisher',
        name='minimal_publisher'
    )

    subscriber_node = Node(
        package='test_pkg',
        executable='minimal_subscriber',
        name='minimal_subscriber'
    )

    ld.add_action(publisher_node)
    ld.add_action(subscriber_node)

    return ld
