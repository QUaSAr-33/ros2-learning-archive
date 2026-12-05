import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Bool
from cv_bridge import CvBridge
import cv2
import numpy as np



class VisualizationNode(Node):
    def __init__(self):
        super().__init__('visualization_node')
        self.bridge = CvBridge()
        self.image_sub = self.create_subscription(Image, 'webcam_frames', self.image_callback, 10)
        self.fire_sub = self.create_subscription(Bool, 'fire_alert', self.fire_callback, 10)
        self.fire_detected = False
    def fire_callback(self, msg):
        self.fire_detected = msg.data
    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        lower = np.array([0, 150, 150])
        upper = np.array([35, 255, 255])
        mask = cv2.inRange(hsv, lower, upper)
        mask_colored = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
        overlay = cv2.addWeighted(frame, 0.7, mask_colored, 0.3, 0)
        status = "FIRE DETECTED!" if self.fire_detected else "No Fire"
        color = (0, 0, 255) if self.fire_detected else (0, 255, 0)
        cv2.putText(overlay, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
        cv2.imshow('Fire Detection', overlay)
        cv2.waitKey(1) 
def main(args=None):
    rclpy.init(args=args)
    visualization_node = VisualizationNode()
    rclpy.spin(visualization_node)
    visualization_node.destroy_node()
    rclpy.shutdown()