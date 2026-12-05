import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16
import serial

class SubscriberNode(Node):
    def __init__(self):
        super().__init__('int_subscriber')
        self.subscription=self.create_subscription(Int16,'processed_int',self.listener_callback,10)
        try:
            self.ser=serial.Serial('/dev/ttyUSB0', 9600)
        except serial.SerialException as e:
            self.get_logger().error(f'Failed to open serial port: {e}')
            raise
    def listener_callback(self,msg):
        try:
            data_str=str(msg.data)+'\n'
            self.ser.write(data_str.encode())
            self.get_logger().info(f'Sent to serial: {msg.data}')
        except serial.SerialException as e:
            self.get_logger().error(f'Failed to write to serial port: {e}')
def main(args=None):
    rclpy.init(args=args)
    node=SubscriberNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
if __name__=='__main__':
    main()
