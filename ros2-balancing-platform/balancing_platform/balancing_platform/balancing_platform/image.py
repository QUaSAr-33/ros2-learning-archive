import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np
class VisionNode(Node):
    def __init__(self):
        super().__init__('image.py')
        self.get_logger("Initiallized")
        self.bridge = CvBridge
        self.subscription = self.create_subscription(Image,'/image_raw',self.image_callback,10)
        self.publisher = self.create_publisher(Image,'/Image_processed', 10)
    def image_callback(self,msg):
        frame = self.bridge.imgmsg_to_cv2(msg,desired_encoding='bgr8')
        processed = self.process_frame(frame)
        cv2.waitkey(1)
        img_msg = self.bridge.cv2_to_imgmsg(processed, encoding= 'bgr8')
        self.publisher.publish(img_msg)
    def process_frame(self,frame):
        hsv = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
        lower_red1 = np.array([0,120,70])
        upper_red1 = np.array([10,255,255])
        lower_red2 = np.array([170,120,70])
        upper_red2 = np.array([180,255,255])
        mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
        mask2 = cv2.inRange(hsv, lower_red2,upper_red2)
        mask = cv2.bitwise_or(mask1,mask2)
        mask = cv2.GaussianBlur(mask,(9,9),0)
        mask = cv2.erode(mask, None,iterations=2)
        mask = cv2.dilate(mask, None,iterations=2)
        return mask
    def main(args = None):
        rclpy.init(args=args)
        node = VisionNode()
        try:
            rclpy.spin(node)
        except KeyboardInterrupt:
            pass
        node.destroy_node()
        cv2.destroyAllWindows
        rclpy.shutdown()
    if __name__ == "__main__":
        main()
