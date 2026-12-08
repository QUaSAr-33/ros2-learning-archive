#!/usr/bin/env python3
"""blue_filter_node.py

Subscribe to a camera image topic, detect blue objects, and publish a list
of detected rotated rectangles (as JSON) on the topic `/blue_rectangles`.

Each rectangle is a dict: {cx, cy, w, h, angle, area}
"""
import json

import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge


class BlueFilterNode(Node):
	def __init__(self):
		super().__init__('blue_filter_node')
		self.declare_parameter('image_topic', '/camera/image_raw')
		self.declare_parameter('area_threshold', 500)
		self.declare_parameter('visualize', False)

		image_topic = self.get_parameter('image_topic').get_parameter_value().string_value
		self.area_threshold = self.get_parameter('area_threshold').get_parameter_value().integer_value
		self.visualize = bool(self.get_parameter('visualize').value)

		self.bridge = CvBridge()
		self.subscription = self.create_subscription(
			Image, image_topic, self.image_callback, 10
		)
		self.pub = self.create_publisher(String, 'blue_rectangles', 10)

		self.get_logger().info(f'BlueFilterNode subscribing to {image_topic} and publishing /blue_rectangles')

	def image_callback(self, msg: Image):
		try:
			cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
		except Exception as e:
			self.get_logger().error(f'cv_bridge conversion failed: {e}')
			return

		hsv = cv2.cvtColor(cv_image, cv2.COLOR_BGR2HSV)

		# Typical blue range in HSV; tweak if needed for your lighting/camera
		lower_blue = np.array([90, 60, 50])
		upper_blue = np.array([140, 255, 255])

		mask = cv2.inRange(hsv, lower_blue, upper_blue)
		kernel = np.ones((5, 5), np.uint8)
		mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

		contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
		image=cv_image.copy()
		cv2.drawContours(image, contours, -1, (0,255,0), 3)
		if self.visualize:
			cv2.imshow("Contours", image)

		rects = []
		for cnt in contours:
			area = cv2.contourArea(cnt)
			if area < self.area_threshold:
				continue

			rect = cv2.minAreaRect(cnt)  # ((cx,cy),(w,h),angle)
			(cx, cy), (w, h), angle = rect
			rects.append({
				'cx': float(cx),
				'cy': float(cy),
				'w': float(w),
				'h': float(h),
				'angle': float(angle),
				'area': float(area),
			})

		# Publish JSON string with list of rectangles
		# draw rotated rectangles on the image for visualization
		try:
			for r in rects:
				# construct box points from rectangle parameters and draw
				box = cv2.boxPoints(((r['cx'], r['cy']), (r['w'], r['h']), r['angle']))
				box = box.astype(int)
				cv2.drawContours(image, [box], 0, (0, 0, 255), 2)
			if self.visualize:
				cv2.imshow('Detected Rectangles', image)
				cv2.waitKey(1)
		except Exception:
			# visualization must not interfere with normal operation
			pass

		try:
			self.pub.publish(String(data=json.dumps(rects)))
		except Exception as e:
			self.get_logger().error(f'Failed to publish rectangles: {e}')
		


def main(args=None):
	rclpy.init(args=args)
	node = BlueFilterNode()
	try:
		rclpy.spin(node)
	except KeyboardInterrupt:
		pass
	finally:
		node.destroy_node()
		rclpy.shutdown()


if __name__ == '__main__':
	main()

