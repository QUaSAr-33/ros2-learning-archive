"""Launch file to start all blue_rectangle nodes for testing."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    ld = LaunchDescription()

    # launch arguments
    image_topic = DeclareLaunchArgument('image_topic', default_value='/camera/image_raw')
    serial_port = DeclareLaunchArgument('serial_port', default_value='/dev/ttyUSB0')
    baudrate = DeclareLaunchArgument('baudrate', default_value='115200')
    synthetic = DeclareLaunchArgument('synthetic', default_value='false')
    gui = DeclareLaunchArgument('gui', default_value='false')

    ld.add_action(image_topic)
    ld.add_action(serial_port)
    ld.add_action(baudrate)
    ld.add_action(synthetic)
    ld.add_action(gui)

    camera = Node(
        package='blue_rectangle',
        executable='camera_node',
        name='blue_camera_node',
        output='screen',
        parameters=[{'synthetic': LaunchConfiguration('synthetic')}],
    )

    # Nodes
    blue_filter = Node(
        package='blue_rectangle',
        executable='blue_filter_node',
        name='blue_filter_node',
        output='screen',
        parameters=[{
            'image_topic': LaunchConfiguration('image_topic'),
            'visualize': LaunchConfiguration('gui'),
        }],
    )

    largest = Node(
        package='blue_rectangle',
        executable='largest_blue_node',
        name='largest_blue_node',
        output='screen',
    )

    coord = Node(
        package='blue_rectangle',
        executable='coordinate_node',
        name='coordinate_node',
        output='screen',
    )

    action = Node(
        package='blue_rectangle',
        executable='action_node',
        name='action_node',
        output='screen',
        parameters=[{'serial_port': LaunchConfiguration('serial_port'), 'baudrate': LaunchConfiguration('baudrate')}],
    )

    ld.add_action(camera)
    ld.add_action(blue_filter)
    ld.add_action(largest)
    ld.add_action(coord)
    ld.add_action(action)

    return ld
