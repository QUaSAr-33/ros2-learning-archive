import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2


class GrayscaleConverter(Node):
    def __init__(self):
        super().__init__('grayscale_converter')
        self.get_logger().info('Grayscale Converter Node has been started.')
        self.bridge = CvBridge()
        self.subscription = self.create_subscription(
            Image,
            '/image_raw',
            self.image_callback,
            10)
        self.publisher = self.create_publisher(Image, '/image_gray', 10)
    def image_callback(self, msg):
        try:
            frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
            gray_msg = self.bridge.cv2_to_imgmsg(gray_bgr, encoding='bgr8')
            self.publisher.publish(gray_msg)
            cv2.imshow('Grayscale Image', gray_bgr)
            cv2.waitKey(1)
        except Exception as e:
            self.get_logger().error(f'Error processing image: {e}')
def main(args=None):
    rclpy.init(args=args)
    grayscale_converter = GrayscaleConverter()
    rclpy.spin(grayscale_converter)
    grayscale_converter.destroy_node()
    rclpy.shutdown()
if __name__ == '__main__':
    main()
    
        