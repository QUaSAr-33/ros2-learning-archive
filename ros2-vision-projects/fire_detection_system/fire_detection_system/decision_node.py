import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool


class DecisionNode(Node):
    def __init__(self):
        super().__init__('decision_node')
        self.subscription = self.create_subscription(Bool, 'fire_alert', self.alert_callback, 10)
        self.publisher = self.create_publisher(Bool, 'final_fire_cmd', 10)
        self.counter = 0
    def alert_callback(self, msg):
        if msg.data:
            self.counter += 1
        else:
            self.counter = 0
        final_msg = Bool()
        final_msg.data = self.counter >= 3
        self.publisher.publish(final_msg)
def main(args = None):
    rclpy.init(args= args)
    node = DecisionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()