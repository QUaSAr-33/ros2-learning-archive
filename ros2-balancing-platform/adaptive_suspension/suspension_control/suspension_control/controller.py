import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class PIDController(Node):
    def __init__(self):
        super().__init__('suspension_controller')

        self.declare_parameter('kp', 800.0)
        self.declare_parameter('kd', 50.0)
        self.declare_parameter('ki', 0.0)

        self.kp = self.get_parameter('kp').value
        self.kd = self.get_parameter('kd').value
        self.ki = self.get_parameter('ki').value

        self.integral = 0.0
        self.prev_error = 0.0
        self.dt = 0.01

        self.create_subscription(Float32, 'suspension/body_accel', self.accel_cb, 10)
        self.force_pub = self.create_publisher(Float32, 'suspension/force', 10)

        self.get_logger().info("PID suspension controller started")

    def accel_cb(self, msg):
        error = -msg.data
        self.integral += error * self.dt
        derivative = (error - self.prev_error) / self.dt

        force = (
            self.kp * error +
            self.kd * derivative +
            self.ki * self.integral
        )

        self.force_pub.publish(Float32(data=force))
        self.prev_error = error

def main():
    rclpy.init()
    node = PIDController()
    rclpy.spin(node)
    rclpy.shutdown()
