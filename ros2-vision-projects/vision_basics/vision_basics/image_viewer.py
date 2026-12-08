import cv2
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image


class ImageViewer(Node):
    """Subscribes to /image_raw, logs/republishes /image_viewed, and optionally displays GUI."""

    def __init__(self):
        super().__init__('image_viewer')
        self.declare_parameter('visualize', False)
        self.visualize = bool(self.get_parameter('visualize').value)
        self.bridge = CvBridge()
        self.subscription = self.create_subscription(Image, '/image_raw', self.image_callback, 10)
        self.pub_viewed = self.create_publisher(Image, '/image_viewed', 10)
        self.get_logger().info('Image Viewer Node has been started.')

    def image_callback(self, msg: Image):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        out = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        out.header = msg.header
        self.pub_viewed.publish(out)
        if self.visualize:
            cv2.imshow('Camera Image', frame)
            cv2.waitKey(1)

    def destroy_node(self):
        if self.visualize:
            try:
                cv2.destroyAllWindows()
            except Exception:
                pass
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = ImageViewer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
