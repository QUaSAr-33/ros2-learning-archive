import rclpy
from geometry_msgs.msg import Point
from rclpy.node import Node
from std_msgs.msg import String

try:
    import serial
    HAS_SERIAL = True
except ImportError:
    serial = None
    HAS_SERIAL = False


class SerialNode(Node):
    """Sends /plate_tilt commands to platform servos or dry-run topic."""

    def __init__(self):
        super().__init__('serial_node')
        self.declare_parameter('port', '/dev/ttyUSB0')
        self.declare_parameter('baudrate', 115200)
        port = str(self.get_parameter('port').value)
        baud = int(self.get_parameter('baudrate').value)

        self.ser = None
        if HAS_SERIAL:
            try:
                self.ser = serial.Serial(port, baud, timeout=0.1)
            except Exception:
                self.get_logger().warn(f'Serial {port} unavailable; running in dry-run mode.')

        self.sub = self.create_subscription(Point, '/plate_tilt', self.tilt_cb, 10)
        self.pub_tx = self.create_publisher(String, '/platform/serial_tx', 10)
        self.get_logger().info('Balancing platform SerialNode initialized.')

    def tilt_cb(self, msg: Point):
        packet = f'R:{msg.x:+.2f},P:{msg.y:+.2f}'
        if self.ser is not None and self.ser.is_open:
            try:
                self.ser.write((packet + '\n').encode('ascii'))
            except Exception:
                self.ser = None
        self.pub_tx.publish(String(data=packet))

    def destroy_node(self):
        if self.ser is not None and self.ser.is_open:
            self.ser.close()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = SerialNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
