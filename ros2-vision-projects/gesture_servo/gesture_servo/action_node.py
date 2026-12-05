import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PointStamped
from rclpy.parameter import Parameter
import math
import time
try:
	import serial
	_HAS_SERIAL = True
except Exception:
	serial = None
	_HAS_SERIAL = False
class ActionNode(Node):
	def __init__(self):
		super().__init__('action_node')
		self.declare_parameter('image_width', 640)
		self.declare_parameter('min_angle', 0)
		self.declare_parameter('max_angle', 180)
		self.declare_parameter('center_angle', 90)
		self.declare_parameter('serial_port', '/dev/ttyUSB0')
		self.declare_parameter('baudrate', 115200)  
		self.declare_parameter('send_on_no_object', True)
		self.image_width = self.get_parameter('image_width').value
		self.min_angle = self.get_parameter('min_angle').value
		self.max_angle = self.get_parameter('max_angle').value
		self.center_angle = self.get_parameter('center_angle').value
		self.serial_port = self.get_parameter('serial_port').value
		self.baudrate = self.get_parameter('baudrate').value
		self.send_on_no_object = self.get_parameter('send_on_no_object').value
		# Allow enabling/disabling serial from parameters
		self.declare_parameter('serial_enabled', True)
		self.serial_enabled = self.get_parameter('serial_enabled').value
		self.get_logger().info(f'Action Node starting (image_width={self.image_width})')
		self.ser = None

		# Try to open serial port if enabled
		if self.serial_enabled:
			self.open_serial()
		else:
			self.get_logger().info('Serial disabled by parameter; running in dry-run mode')
		self.sub = self.create_subscription(
			PointStamped,
			'red_centroid',  # removed leading slash
			self.centroid_cb,
			10)
		self.last_angle = None
		self.get_logger().info('Subscribed to red_centroid topic')
	def centroid_cb(self, msg: PointStamped) -> None:
		try:
			cx = float(msg.point.x)
		except Exception:
			self.get_logger().warning('Received invalid centroid message')
			return
		if cx < 0:
			if self.send_on_no_object:
				angle = float(self.center_angle)
			else:
				self.get_logger().debug('No object detected; not sending')
				return
		else:
			width = float(self.image_width) if self.image_width and self.image_width > 0 else 640.0
			half = width / 2.0
			offset_norm = (cx - half) / half 
			offset_norm = max(-1.0, min(1.0, offset_norm))
			max_left = float(self.center_angle - self.min_angle)
			max_right = float(self.max_angle - self.center_angle)
			max_offset_angle = max(max_left, max_right)
			angle = float(self.center_angle) + offset_norm * max_offset_angle
			angle = max(float(self.min_angle), min(float(self.max_angle), angle))
			self.get_logger().info(f'Centroid at x={cx:.1f}, normalized offset={offset_norm:.2f}')
		
		angle_int = int(round(angle))
		out_str = f's{angle_int}\n'

		# Ensure serial is open if enabled
		if self.serial_enabled:
			if not self.ser and _HAS_SERIAL:
				self.open_serial()
			if self.ser:
				try:
					self.ser.write(out_str.encode('utf-8'))
					self.ser.flush()
					self.get_logger().info(f'Sent serial: {out_str.strip()}')
				except Exception as e:
					self.get_logger().warning(f'Failed to write to serial: {e} -- will retry on next message')
					# close so next attempt will reopen
					try:
						self.ser.close()
					except Exception:
						pass
					self.ser = None
			else:
				self.get_logger().warning('pyserial not available or failed to open; cannot send serial')
		else:
			# Dry-run mode: just log what would be sent
			self.get_logger().info(f'(dry-run) would send: {out_str.strip()}')
		self.last_angle = angle_int

	def open_serial(self):
		"""Attempt to open the configured serial port.

		This will set self.ser on success or leave it None on failure.
		"""
		if not _HAS_SERIAL:
			self.get_logger().warning('pyserial not installed in this environment')
			return
		try:
			self.get_logger().info(f'Opening serial port {self.serial_port} @ {self.baudrate}')
			self.ser = serial.Serial(self.serial_port, self.baudrate, timeout=0.5)
			# give the device a short time to settle
			time.sleep(0.1)
			if self.ser and self.ser.is_open:
				self.get_logger().info(f'Opened serial port {self.serial_port} at {self.baudrate}')
			else:
				self.get_logger().warning(f'Could not open serial port {self.serial_port}')
		except Exception as e:
			self.ser = None
			self.get_logger().warning(f'Failed to open serial port {self.serial_port}: {e}')
def main(args=None):
	rclpy.init(args=args)
	node = ActionNode()
	try:
		rclpy.spin(node)
	except KeyboardInterrupt:
		pass
	finally:
		try:
			if node.ser and node.ser.is_open:
				node.ser.close()
		except Exception:
			pass
		node.destroy_node()
		rclpy.shutdown()


if __name__ == '__main__':
	main()

