import cv2
import rclpy
from cv_bridge import CvBridge
from geometry_msgs.msg import PointStamped
from rclpy.node import Node
from sensor_msgs.msg import Image


class PositionNode(Node):
    """Computes normalized ball position [-0.5..0.5] from /image_processed mask."""

    def __init__(self):
        super().__init__('position_node')
        self.bridge = CvBridge()
        self.sub = self.create_subscription(Image, '/image_processed', self.mask_cb, 10)
        self.pub = self.create_publisher(PointStamped, '/ball_position', 10)
        self.get_logger().info('Balancing platform PositionNode initialized.')

    def mask_cb(self, msg: Image):
        mask = self.bridge.imgmsg_to_cv2(msg, desired_encoding='mono8')
        h, w = mask.shape[:2]
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            return
        largest = max(contours, key=cv2.contourArea)
        if cv2.contourArea(largest) < 50:
            return
        m = cv2.moments(largest)
        if m['m00'] == 0:
            return
        cx = m['m10'] / m['m00']
        cy = m['m01'] / m['m00']

        pt = PointStamped()
        pt.header = msg.header
        pt.point.x = float((cx / w) - 0.5)
        pt.point.y = float((cy / h) - 0.5)
        pt.point.z = 0.0
        self.pub.publish(pt)


def main(args=None):
    rclpy.init(args=args)
    node = PositionNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
