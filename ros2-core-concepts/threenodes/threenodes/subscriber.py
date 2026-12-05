import rclpy
from rclpy.node import Node
from std_msgs.msg import String



class SubscriberNode(Node):
    def __init__(self):
        super().__init__('number_subscriber')
        self.subscription = self.create_subscription(String, 'processed_number', self.listener_callback, 10) 
    def listener_callback(self, msg):
        self.get_logger().info(f"Received processed message: {msg.data}")
def main(args=None):
    rclpy.init(args=args)
    node = SubscriberNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
if __name__ == '__main__':
    main()