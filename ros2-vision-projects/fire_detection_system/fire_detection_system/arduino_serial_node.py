import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool
import serial


class ArduinoNode(Node):
    def __init__(self):
        super().__init__('arduino_serial_node')
        self.subscription = self.create_subscription(Bool, 'final_fire_cmd', self.cmd_callback, 10)
        self.ser = serial.Serial('/dev/ttyUSB0', 9600)
    def cmd_callback(self, msg):
        if msg.data:
            self.ser.write(b'1')
        else:
            self.ser.write(b'0')
def main(args = None):
    rclpy.init(args= args)
    node = ArduinoNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()