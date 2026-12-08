import cv2
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image


class GrayscaleConverter(Node):
    """Converts /image_raw frames to grayscale and publishes /image_gray."""

    def __init__(self):
        super().__init__('grayscale_converter')
        self.declare_parameter('visualize', False)
        self.visualize = bool(self.get_parameter('visualize').value)
        self.bridge = CvBridge()
        self.subscription = self.create_subscription(Image, '/image_raw', self.image_callback, 10)
        self.publisher = self.create_publisher(Image, '/image_gray', 10)
        self.get_logger().info('Grayscale Converter Node has been started.')

    def image_callback(self, msg: Image):
        try:
            frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
            gray_msg = self.bridge.cv2_to_imgmsg(gray_bgr, encoding='bgr8')
            gray_msg.header = msg.header
            self.publisher.publish(gray_msg)
            if self.visualize:
                cv2.imshow('Grayscale Image', gray_bgr)
                cv2.waitKey(1)
        except Exception as exc:
            self.get_logger().error(f'Error processing image: {exc}')

    def destroy_node(self):
        if self.visualize:
            try:
                cv2.destroyAllWindows()
            except Exception:
                pass
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = GrayscaleConverter()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
