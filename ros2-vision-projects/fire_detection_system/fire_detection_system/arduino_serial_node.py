import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool, String

try:
    import serial
    HAS_SERIAL = True
except ImportError:
    serial = None
    HAS_SERIAL = False


class ArduinoNode(Node):
    """Writes fire actuator commands to serial or dry-run topic."""

    def __init__(self):
        super().__init__('arduino_serial_node')
        self.declare_parameter('port', '/dev/ttyUSB0')
        self.declare_parameter('baudrate', 9600)
        port = str(self.get_parameter('port').value)
        baud = int(self.get_parameter('baudrate').value)

        self.ser = None
        if HAS_SERIAL:
            try:
                self.ser = serial.Serial(port, baud, timeout=0.1)
            except Exception:
                self.get_logger().warn(f'Serial {port} unavailable; running in dry-run mode.')

        self.subscription = self.create_subscription(Bool, 'final_fire_cmd', self.cmd_callback, 10)
        self.status_pub = self.create_publisher(String, 'fire_actuator_status', 10)

    def cmd_callback(self, msg: Bool):
        byte_cmd = b'1' if msg.data else b'0'
        if self.ser is not None and self.ser.is_open:
            try:
                self.ser.write(byte_cmd)
            except Exception:
                self.ser = None
        self.status_pub.publish(String(data='ALARM_ON' if msg.data else 'ALARM_OFF'))

    def destroy_node(self):
        if self.ser is not None and self.ser.is_open:
            self.ser.close()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = ArduinoNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
