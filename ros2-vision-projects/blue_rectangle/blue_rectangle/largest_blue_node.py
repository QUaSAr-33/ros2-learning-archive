#!/usr/bin/env python3
"""largest_blue_node.py

Subscribe to `/blue_rectangles` (JSON list) and publish the largest
rectangle (by area) on `/largest_rectangle` as a JSON object.
"""
import json

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class LargestBlueNode(Node):
	def __init__(self):
		super().__init__('largest_blue_node')
		self.sub = self.create_subscription(String, 'blue_rectangles', self.cb, 10)
		self.pub = self.create_publisher(String, 'largest_rectangle', 10)
		self.get_logger().info('LargestBlueNode listening on /blue_rectangles and publishing /largest_rectangle')

	def cb(self, msg: String):
		try:
			rects = json.loads(msg.data)
		except Exception:
			self.get_logger().warning('Received malformed rectangles JSON')
			return

		if not rects:
			# publish empty payload
			self.pub.publish(String(data=json.dumps({})))
			return

		# pick rectangle with max area
		best = max(rects, key=lambda r: r.get('area', 0))
		try:
			self.pub.publish(String(data=json.dumps(best)))
		except Exception as e:
			self.get_logger().error(f'Failed to publish largest rectangle: {e}')


def main(args=None):
	rclpy.init(args=args)
	node = LargestBlueNode()
	try:
		rclpy.spin(node)
	except KeyboardInterrupt:
		pass
	finally:
		node.destroy_node()
		rclpy.shutdown()


if __name__ == '__main__':
	main()
