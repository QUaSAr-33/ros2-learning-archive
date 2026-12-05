import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16, String


class ProcessorNode(Node):
    def __init__(self):
        super().__init__('number_processor')
        self.subscription = self.create_subscription(Int16, 'number', self.process, 10)
        self.publisher = self.create_publisher(String, 'processed_number', 10)
    def process(self,msg):
        received_number = msg.data
        processed_string = "hello" if received_number % 2 == 0 else "bye"
        msg2=String()
        msg2.data=processed_string
        self.publisher.publish(msg2)
        self.get_logger().info(f"Received: {received_number}, Published: {processed_string}")
def main(args=None):
    rclpy.init(args=args)
    node = ProcessorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
if __name__ == '__main__':
    main()
