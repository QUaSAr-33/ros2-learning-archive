import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np
class RedFilterNode(Node):
    def __init__(self):
        super().__init__('red_filter_node')
        self.declare_parameter('visualize', False)
        self.visualize = bool(self.get_parameter('visualize').value)
        self.subscription = self.create_subscription(
            Image,
            'image_raw',  # from camera
            self.listener_callback,
            10)
        self.publisher = self.create_publisher(Image, 'red_image_mask', 10)  # removed leading slash
        self.bridge = CvBridge()
        
        if self.visualize:
            cv2.namedWindow('Red Detection', cv2.WINDOW_AUTOSIZE)
        self.get_logger().info('Red Filter Node has been started.')
    def listener_callback(self, msg):
        cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        hsv_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2HSV)
        lower_red1 = np.array([0, 100, 100])
        upper_red1 = np.array([10, 255, 255])
        lower_red2 = np.array([160, 100, 100])
        upper_red2 = np.array([180, 255, 255])
        mask1 = cv2.inRange(hsv_image, lower_red1, upper_red1)
        mask2 = cv2.inRange(hsv_image, lower_red2, upper_red2)
        red_mask = cv2.bitwise_or(mask1, mask2)
        # Optional: clean up mask with morphological operations
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5,5))
        red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, kernel)
        red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_CLOSE, kernel)
        
        # Publish binary mask
        mask_msg = self.bridge.cv2_to_imgmsg(red_mask, encoding='mono8')
        mask_msg.header = msg.header  # Preserve timestamp and frame_id
        self.publisher.publish(mask_msg)
        
        if self.visualize:
            cv2.imshow('Red Detection', np.hstack([cv_image, cv2.cvtColor(red_mask, cv2.COLOR_GRAY2BGR)]))
            cv2.waitKey(1)
def main(args=None):
    rclpy.init(args=args)
    red_filter_node = RedFilterNode()
    try:
        rclpy.spin(red_filter_node)
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()
        red_filter_node.destroy_node()
        rclpy.shutdown()
if __name__ == '__main__':
    main()