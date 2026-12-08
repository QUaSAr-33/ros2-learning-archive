import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image


class CameraNode(Node):
    """Publishes webcam or synthetic red-ball frames on /image_raw for balancing_platform."""

    def __init__(self):
        super().__init__('balancing_camera_node')
        self.declare_parameter('device_id', 0)
        self.declare_parameter('synthetic', False)
        self.declare_parameter('fps', 30)

        dev = int(self.get_parameter('device_id').value)
        self.use_synthetic = bool(self.get_parameter('synthetic').value)
        fps = max(1, int(self.get_parameter('fps').value))

        self.bridge = CvBridge()
        self.pub = self.create_publisher(Image, '/image_raw', 10)
        self.cap = None
        self._t = 0

        if not self.use_synthetic:
            cap = cv2.VideoCapture(dev, cv2.CAP_V4L2)
            if cap.isOpened():
                self.cap = cap
            else:
                cap.release()
                self.use_synthetic = True
                self.get_logger().warn('Webcam unavailable; using synthetic balancing ball camera.')

        self.timer = self.create_timer(1.0 / fps, self.tick)

    def tick(self):
        if self.use_synthetic or self.cap is None:
            self._t += 1
            frame = np.full((480, 640, 3), 30, dtype=np.uint8)
            cx = int(320 + 160 * np.cos(self._t * 0.06))
            cy = int(240 + 110 * np.sin(self._t * 0.08))
            cv2.circle(frame, (cx, cy), 22, (15, 15, 235), -1)
        else:
            ret, frame = self.cap.read()
            if not ret or frame is None:
                self.use_synthetic = True
                return
            frame = cv2.resize(frame, (640, 480))

        msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        msg.header.stamp = self.get_clock().now().to_msg()
        self.pub.publish(msg)

    def destroy_node(self):
        if self.cap is not None and self.cap.isOpened():
            self.cap.release()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = CameraNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
