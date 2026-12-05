import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16
import random

class PublisherNode(Node):
    def __init__(self):
        super().__init__('number_publisher')
        self.publisher = self.create_publisher(Int16, 'number', 10)
        self.timer = self.create_timer(1.0, self.publish_number)
    def publish_number(self):
        msg = Int16()
        msg.data = random.randint(1, 100)
        self.publisher.publish(msg)
        self.get_logger().info(f"Published: {msg.data}")
def main(args=None):
    rclpy.init(args=args)
    node = PublisherNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
if __name__ == '__main__':
    main()

