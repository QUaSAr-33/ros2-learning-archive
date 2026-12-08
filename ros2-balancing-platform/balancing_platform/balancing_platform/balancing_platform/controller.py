import time
import rclpy
from geometry_msgs.msg import Point, PointStamped
from rclpy.node import Node


class ControllerNode(Node):
    """2D PID controller converting /ball_position into /plate_tilt (x=roll, y=pitch)."""

    def __init__(self):
        super().__init__('controller_node')
        self.declare_parameter('kp', 25.0)
        self.declare_parameter('kd', 8.0)
        self.kp = float(self.get_parameter('kp').value)
        self.kd = float(self.get_parameter('kd').value)
        self.prev_x = 0.0
        self.prev_y = 0.0
        self.prev_t = time.monotonic()

        self.sub = self.create_subscription(PointStamped, '/ball_position', self.pos_cb, 10)
        self.pub = self.create_publisher(Point, '/plate_tilt', 10)
        self.get_logger().info('Balancing platform ControllerNode initialized.')

    def pos_cb(self, msg: PointStamped):
        now = time.monotonic()
        dt = max(1e-3, now - self.prev_t)
        self.prev_t = now
        err_x = -float(msg.point.x)
        err_y = -float(msg.point.y)
        dx = (err_x - self.prev_x) / dt
        dy = (err_y - self.prev_y) / dt
        self.prev_x, self.prev_y = err_x, err_y

        roll = max(-15.0, min(15.0, self.kp * err_y + self.kd * dy))
        pitch = max(-15.0, min(15.0, self.kp * err_x + self.kd * dx))
        self.pub.publish(Point(x=float(roll), y=float(pitch), z=0.0))


def main(args=None):
    rclpy.init(args=args)
    node = ControllerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
