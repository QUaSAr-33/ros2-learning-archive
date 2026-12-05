import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16


class ProcessorNode(Node):
    def __init__(self):
        super().__init__('int_processor')
        self.subscription = self.create_subscription(Int16, 'random_int', self.process, 10)
        self.publisher = self.create_publisher(Int16, 'processed_int',10)
    def process(self, msg):
        processed_msg = Int16()
        processed_msg.data = is_prime(msg.data)
        self.publisher.publish(processed_msg)
        self.get_logger().info(f'Processed: {msg.data} is prime: {processed_msg.data}')
def is_prime(n):
    if n <= 1:
        return 0
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return 0
    return 1
def main(args=None):
    rclpy.init(args=args)
    node = ProcessorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()