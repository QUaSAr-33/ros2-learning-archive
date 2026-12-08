import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image


class WebcamNode(Node):
    """Publishes webcam frames or synthetic flickering fire frames on webcam_frames."""

    def __init__(self):
        super().__init__('webcam_node')
        self.declare_parameter('synthetic', False)
        self.use_synthetic = bool(self.get_parameter('synthetic').value)
        self.publisher_ = self.create_publisher(Image, 'webcam_frames', 10)
        self.bridge = CvBridge()
        self.cap = None
        self._t = 0

        if not self.use_synthetic:
            cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
            if cap.isOpened():
                self.cap = cap
            else:
                cap.release()
                self.use_synthetic = True
                self.get_logger().warn('Webcam unavailable; using synthetic fire test stream.')

        self.timer = self.create_timer(0.1, self.timer_callback)

    def timer_callback(self):
        if self.use_synthetic or self.cap is None:
            self._t += 1
            frame = np.full((360, 480, 3), 25, dtype=np.uint8)
            radius = 65 + int(15 * np.sin(self._t * 0.4))
            # HSV H=15, S=230, V=250 -> bright orange flame inside [0..35, 150..255, 150..255]
            cv2.circle(frame, (240, 180), radius, (10, 130, 250), -1)
        else:
            ret, frame = self.cap.read()
            if not ret or frame is None:
                self.use_synthetic = True
                return

        msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        msg.header.stamp = self.get_clock().now().to_msg()
        self.publisher_.publish(msg)

    def destroy_node(self):
        if self.cap is not None and self.cap.isOpened():
            self.cap.release()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = WebcamNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
