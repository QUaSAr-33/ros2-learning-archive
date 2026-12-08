import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import PointStamped, Point
from cv_bridge import CvBridge
import cv2
import numpy as np


class CentroidNode(Node):
    """Subscribe to a red mask image, compute centroid of the largest blob,
    and publish the centroid as a PointStamped on /red_centroid.

    Publishes x,y in pixel coordinates (origin top-left), z=0.
    If no object is found, publishes x=-1, y=-1.
    """

    def __init__(self):
        super().__init__('centroid_node')
        self.declare_parameter('visualize', False)
        self.visualize = bool(self.get_parameter('visualize').value)
        self.subscription = self.create_subscription(
            Image,
            '/red_image_mask',
            self.listener_callback,
            10)
        self.publisher = self.create_publisher(PointStamped, '/red_centroid', 10)
        self.bridge = CvBridge()
        if self.visualize:
            cv2.namedWindow('Red Object Tracking', cv2.WINDOW_AUTOSIZE)
        self.get_logger().info('Centroid Node has been started.')

    def listener_callback(self, msg: Image) -> None:
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='mono8')
        except Exception as e:
            self.get_logger().warning(f'cv_bridge conversion failed: {e}, trying bgr8->gray')
            cv_color = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            cv_image = cv2.cvtColor(cv_color, cv2.COLOR_BGR2GRAY)

        # Make a color version for visualization
        vis_image = cv2.cvtColor(cv_image, cv2.COLOR_GRAY2BGR)

        _, binary = cv2.threshold(cv_image, 127, 255, cv2.THRESH_BINARY)
        contours_info = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if len(contours_info) == 3:
            _, contours, _ = contours_info
        else:
            contours, _ = contours_info

        point_msg = PointStamped()
        point_msg.header = msg.header

        if not contours:
            point_msg.point = Point(x=-1.0, y=-1.0, z=0.0)
            self.publisher.publish(point_msg)
            if self.visualize:
                cv2.imshow('Red Object Tracking', vis_image)
                cv2.waitKey(1)
            return

        # Find and draw the largest contour
        largest = max(contours, key=cv2.contourArea)
        cv2.drawContours(vis_image, [largest], -1, (0, 255, 0), 2)

        M = cv2.moments(largest)
        if M.get('m00', 0) == 0:
            point_msg.point = Point(x=-1.0, y=-1.0, z=0.0)
            self.publisher.publish(point_msg)
            if self.visualize:
                cv2.imshow('Red Object Tracking', vis_image)
                cv2.waitKey(1)
            return

        cx = float(M['m10'] / M['m00'])
        cy = float(M['m01'] / M['m00'])

        # Draw centroid
        cv2.circle(vis_image, (int(cx), int(cy)), 5, (0, 0, 255), -1)
        cv2.putText(vis_image, f'({int(cx)}, {int(cy)})', 
                    (int(cx) + 10, int(cy)), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

        point_msg.point = Point(x=cx, y=cy, z=0.0)
        self.publisher.publish(point_msg)

        # Show the visualization
        if self.visualize:
            cv2.imshow('Red Object Tracking', vis_image)
            cv2.waitKey(1)
def main(args=None):
    rclpy.init(args=args)
    centroid_node = CentroidNode()
    try:
        rclpy.spin(centroid_node)
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()
        centroid_node.destroy_node()
        rclpy.shutdown()
if __name__ == '__main__':
    main()