import rclpy
from rclpy.node import Node
import cv2
from sensor_msgs.msg import Image
from std_msgs.msg import Bool
import numpy as np
from cv_bridge import CvBridge

class FireDetectionNode(Node):
    def __init__(self):
        super().__init__('fire_detection_node')
        self.subscription = self.create_subscription(Image, 'webcam_frames',self.image_callback, 10)
        self.publisher = self.create_publisher(Bool, 'fire_alert', 10)
        self.bridge = CvBridge()
    def image_callback(self,msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        lower = np.array([0, 150, 150])
        upper = np.array([35, 255, 255])
        mask = cv2.inRange(hsv, lower, upper)
        fire_pixels = cv2.countNonZero(mask)
        fire_detected = fire_pixels > 5000
        alert_msg = Bool()
        alert_msg.data = fire_detected
        self.publisher.publish(alert_msg)
def main(args = None):
    rclpy.init(args= args)
    node = FireDetectionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

