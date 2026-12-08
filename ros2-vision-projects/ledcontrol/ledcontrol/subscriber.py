import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16, String

try:
    import serial
    HAS_SERIAL = True
except ImportError:
    serial = None
    HAS_SERIAL = False


class SubscriberNode(Node):
    """Writes LED state to serial or dry-run /led_status topic."""

    def __init__(self):
        super().__init__('int_subscriber')
        self.declare_parameter('port', '/dev/ttyUSB0')
        self.declare_parameter('baudrate', 9600)
        port = str(self.get_parameter('port').value)
        baud = int(self.get_parameter('baudrate').value)

        self.ser = None
        if HAS_SERIAL:
            try:
                self.ser = serial.Serial(port, baud, timeout=0.1)
            except Exception as exc:
                self.get_logger().warn(f'Serial {port} unavailable ({exc}); running in dry-run mode.')

        self.subscription = self.create_subscription(Int16, 'processed_int', self.listener_callback, 10)
        self.status_pub = self.create_publisher(String, 'led_status', 10)

    def listener_callback(self, msg: Int16):
        data_str = str(msg.data) + '\n'
        if self.ser is not None and self.ser.is_open:
            try:
                self.ser.write(data_str.encode())
            except Exception:
                self.ser = None
        state = 'LED_ON' if msg.data == 1 else 'LED_OFF'
        self.status_pub.publish(String(data=state))
        self.get_logger().info(f'LED command: {state}')

    def destroy_node(self):
        if self.ser is not None and self.ser.is_open:
            self.ser.close()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = SubscriberNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
