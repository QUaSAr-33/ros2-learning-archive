import math
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class PIDController(Node):
    def __init__(self):
        super().__init__('suspension_controller')

        # Conservative discrete gains so acceleration feedback loop gain remains stable
        self.declare_parameter('kp', 60.0)
        self.declare_parameter('kd', 0.5)
        self.declare_parameter('ki', 5.0)
        self.declare_parameter('max_force', 4000.0)

        self.kp = float(self.get_parameter('kp').value)
        self.kd = float(self.get_parameter('kd').value)
        self.ki = float(self.get_parameter('ki').value)
        self.max_force = float(self.get_parameter('max_force').value)

        self.integral = 0.0
        self.prev_error = 0.0
        self.filt_deriv = 0.0
        self.dt = 0.01

        self.create_subscription(Float32, 'suspension/body_accel', self.accel_cb, 10)
        self.force_pub = self.create_publisher(Float32, 'suspension/force', 10)

        self.get_logger().info("PID suspension controller started")

    def accel_cb(self, msg):
        if not math.isfinite(msg.data):
            return
        error = -float(msg.data)
        self.integral = max(-100.0, min(100.0, self.integral + error * self.dt))
        raw_deriv = (error - self.prev_error) / self.dt
        self.filt_deriv = 0.2 * raw_deriv + 0.8 * self.filt_deriv

        force = (
            self.kp * error +
            self.kd * self.filt_deriv +
            self.ki * self.integral
        )
        force = max(-self.max_force, min(self.max_force, force))

        self.force_pub.publish(Float32(data=float(force)))
        self.prev_error = error

def main():
    rclpy.init()
    node = PIDController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
