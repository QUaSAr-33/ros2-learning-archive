import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Bool


class VisualizationNode(Node):
    """Publishes annotated fire overlay and optionally displays OpenCV window."""

    def __init__(self):
        super().__init__('visualization_node')
        self.declare_parameter('visualize', False)
        self.visualize = bool(self.get_parameter('visualize').value)
        self.bridge = CvBridge()
        self.image_sub = self.create_subscription(Image, 'webcam_frames', self.image_callback, 10)
        self.fire_sub = self.create_subscription(Bool, 'fire_alert', self.fire_callback, 10)
        self.vis_pub = self.create_publisher(Image, 'fire_visualization', 10)
        self.fire_detected = False

    def fire_callback(self, msg: Bool):
        self.fire_detected = bool(msg.data)

    def image_callback(self, msg: Image):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, np.array([0, 150, 150]), np.array([35, 255, 255]))
        mask_colored = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
        overlay = cv2.addWeighted(frame, 0.7, mask_colored, 0.3, 0)
        status = 'FIRE DETECTED!' if self.fire_detected else 'No Fire'
        color = (0, 0, 255) if self.fire_detected else (0, 255, 0)
        cv2.putText(overlay, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

        out = self.bridge.cv2_to_imgmsg(overlay, encoding='bgr8')
        out.header = msg.header
        self.vis_pub.publish(out)

        if self.visualize:
            try:
                cv2.imshow('Fire Detection', overlay)
                cv2.waitKey(1)
            except Exception:
                self.visualize = False

    def destroy_node(self):
        if self.visualize:
            try:
                cv2.destroyAllWindows()
            except Exception:
                pass
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = VisualizationNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
