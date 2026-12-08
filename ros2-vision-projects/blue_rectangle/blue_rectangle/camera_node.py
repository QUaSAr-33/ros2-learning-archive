import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image


class BlueCameraNode(Node):
    """Publishes webcam or rotating synthetic blue rectangle frames onto /camera/image_raw."""

    def __init__(self):
        super().__init__('blue_camera_node')
        self.declare_parameter('synthetic', False)
        self.use_synthetic = bool(self.get_parameter('synthetic').value)
        self.bridge = CvBridge()
        self.pub = self.create_publisher(Image, '/camera/image_raw', 10)
        self.cap = None
        self._t = 0
        if not self.use_synthetic:
            cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
            if cap.isOpened():
                self.cap = cap
            else:
                cap.release()
                self.use_synthetic = True
                self.get_logger().warn('Camera unavailable; using synthetic rotating blue rectangle.')
        self.timer = self.create_timer(0.05, self.tick)

    def tick(self):
        if self.use_synthetic or self.cap is None:
            self._t += 1
            frame = np.full((480, 640, 3), 30, dtype=np.uint8)
            rect = ((320.0, 240.0), (140.0, 70.0), float((self._t * 4) % 180))
            box = cv2.boxPoints(rect).astype(int)
            cv2.fillPoly(frame, [box], (235, 80, 20))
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
    node = BlueCameraNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
