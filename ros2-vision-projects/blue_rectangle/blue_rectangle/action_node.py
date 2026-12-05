#!/usr/bin/env python3
"""action_node.py

Subscribe to `/rectangle_movement` and send the angle and direction to a serial
device using a `serialwrite` helper. If pyserial is not installed or serial
port cannot be opened, fall back to printing the message to stdout.

Payload (JSON) expected: {angle, delta, direction}
"""
import json
import time

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

try:
	import serial
except Exception:
	serial = None


class ActionNode(Node):
	def __init__(self):
		super().__init__('action_node')
		self.declare_parameter('serial_port', '/dev/ttyUSB0')
		self.declare_parameter('baudrate', 115200)

		self.port = self.get_parameter('serial_port').get_parameter_value().string_value
		self.baud = self.get_parameter('baudrate').get_parameter_value().integer_value

		self.sub = self.create_subscription(String, 'rectangle_movement', self.cb, 10)

		self.ser = None
		self.get_logger().info(f'ActionNode will write to serial port {self.port} at {self.baud} baud (if available)')

	def ensure_serial(self):
		if serial is None:
			return False
		if self.ser is None or not getattr(self.ser, 'is_open', False):
			try:
				self.ser = serial.Serial(self.port, self.baud, timeout=1)
				# give device a short moment to initialize
				time.sleep(0.1)
			except Exception as e:
				self.get_logger().error(f'Failed to open serial port {self.port}: {e}')
				self.ser = None
				return False
		return True

	def serialwrite(self, data: str):
		"""Write string data to serial. If serial unavailable, print to stdout.

		This function is intentionally named `serialwrite` as requested.
		"""
		if not self.ensure_serial():
			# fallback
			self.get_logger().warning(f'Serial not available, fallback print: {data.strip()}')
			print(data, end='')
			return False

		try:
			# ensure bytes
			b = data.encode('utf-8')
			self.ser.write(b)
			self.get_logger().info(f'Wrote to serial: {data.strip()}')
			return True
		except Exception as e:
			self.get_logger().error(f'Error writing to serial: {e}')
			return False

	def cb(self, msg: String):
		try:
			payload = json.loads(msg.data)
		except Exception:
			self.get_logger().warning('Malformed rectangle_movement payload')
			return

		angle = payload.get('angle')
		direction = payload.get('direction')
		if angle is None or direction is None:
			return

		out = f"{direction}:{float(angle):.2f}\n"
		self.serialwrite(out)

	def destroy_node(self):
		# close serial if open
		try:
			if self.ser is not None and getattr(self.ser, 'is_open', False):
				self.ser.close()
		except Exception:
			pass
		super().destroy_node()


def main(args=None):
	rclpy.init(args=args)
	node = ActionNode()
	try:
		rclpy.spin(node)
	except KeyboardInterrupt:
		pass
	finally:
		node.destroy_node()
		rclpy.shutdown()


if __name__ == '__main__':
	main()

