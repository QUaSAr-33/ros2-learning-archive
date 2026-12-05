import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import math

class SuspensionSimulator(Node):
    def __init__(self):
        super().__init__('suspension_simulator')

        # Parameters
        self.declare_parameter('mass', 300.0)
        self.declare_parameter('spring_k', 15000.0)
        self.declare_parameter('damper_c', 1200.0)

        self.m = self.get_parameter('mass').value
        self.k = self.get_parameter('spring_k').value
        self.c = self.get_parameter('damper_c').value

        # State
        self.x = 0.0
        self.v = 0.0
        self.t = 0.0
        self.dt = 0.01

        # Inputs
        self.road = 0.0
        self.force = 0.0

        # ROS interfaces
        self.create_subscription(Float32, 'suspension/force', self.force_cb, 10)

        self.wheel_pub = self.create_publisher(Float32, 'suspension/wheel_disp', 10)
        self.accel_pub = self.create_publisher(Float32, 'suspension/body_accel', 10)

        self.timer = self.create_timer(self.dt, self.update)
        self.get_logger().info("Quarter-car suspension simulator started")

    def force_cb(self, msg):
        self.force = msg.data

    def update(self):
        # Road disturbance
        self.road = 0.05 * math.sin(2 * math.pi * 1.0 * self.t)

        # Physics
        acc = (-self.k * (self.x - self.road) - self.c * self.v + self.force) / self.m
        self.v += acc * self.dt
        self.x += self.v * self.dt

        # Publish
        self.wheel_pub.publish(Float32(data=self.road))
        self.accel_pub.publish(Float32(data=acc))

        self.t += self.dt

def main():
    rclpy.init()
    node = SuspensionSimulator()
    rclpy.spin(node)
    rclpy.shutdown()
