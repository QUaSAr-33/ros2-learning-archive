import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image


class VisionBasicsCameraNode(Node):
    """Publishes webcam or synthetic test frames onto /image_raw."""

    def __init__(self):
        super().__init__('vision_basics_camera')
        self.declare_parameter('synthetic', False)
        self.use_synthetic = bool(self.get_parameter('synthetic').value)
        self.bridge = CvBridge()
        self.pub = self.create_publisher(Image, '/image_raw', 10)
        self.cap = None
        self._t = 0
        if not self.use_synthetic:
            cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
            if cap.isOpened():
                self.cap = cap
            else:
                cap.release()
                self.use_synthetic = True
        self.timer = self.create_timer(0.1, self.tick)

    def tick(self):
        if self.use_synthetic or self.cap is None:
            self._t += 1
            frame = np.full((240, 320, 3), 30, dtype=np.uint8)
            cv2.rectangle(frame, (80 + (self._t % 80), 80), (160 + (self._t % 80), 160), (200, 120, 30), -1)
        else:
            ret, frame = self.cap.read()
            if not ret or frame is None:
                self.use_synthetic = True
                return
        msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        msg.header.stamp = self.get_clock().now().to_msg()
        self.pub.publish(msg)

    def destroy_node(self):
        if self.cap is not None and self.cap.isOpened():
            self.cap.release()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = VisionBasicsCameraNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
