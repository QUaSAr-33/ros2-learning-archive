#!/usr/bin/env python3
"""coordinate_node.py

Subscribe to `/largest_rectangle` (single rectangle JSON) and detect whether the
rectangle is rotating clockwise or anticlockwise. Publish movement messages on
`/rectangle_movement` as JSON: {angle, delta, direction}

Direction is one of: 'clockwise', 'anticlockwise', 'stationary'
"""
import json
import math

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


def angle_diff(a, b):
	"""Return smallest signed difference a - b in degrees in range (-180, 180]."""
	d = (a - b + 180) % 360 - 180
	return d


class CoordinateNode(Node):
	def __init__(self):
		super().__init__('coordinate_node')
		self.sub = self.create_subscription(String, 'largest_rectangle', self.cb, 10)
		self.pub = self.create_publisher(String, 'rectangle_movement', 10)
		self.prev_angle = None
		self.get_logger().info('CoordinateNode listening on /largest_rectangle and publishing /rectangle_movement')

	def cb(self, msg: String):
		try:
			rect = json.loads(msg.data)
		except Exception:
			self.get_logger().warning('Malformed largest_rectangle payload')
			return

		if not rect or 'angle' not in rect:
			# nothing to do
			return

		angle = float(rect['angle'])

		if self.prev_angle is None:
			direction = 'stationary'
			delta = 0.0
		else:
			d = angle_diff(angle, self.prev_angle)
			delta = float(d)
			# threshold to avoid jitter
			if abs(delta) < 1.0:
				direction = 'stationary'
			elif delta > 0:
				direction = 'anticlockwise'
			else:
				direction = 'clockwise'

		self.prev_angle = angle

		payload = {'angle': angle, 'delta': delta, 'direction': direction}
		try:
			self.pub.publish(String(data=json.dumps(payload)))
		except Exception as e:
			self.get_logger().error(f'Failed to publish movement: {e}')


def main(args=None):
	rclpy.init(args=args)
	node = CoordinateNode()
	try:
		rclpy.spin(node)
	except KeyboardInterrupt:
		pass
	finally:
		node.destroy_node()
		rclpy.shutdown()


if __name__ == '__main__':
	main()

