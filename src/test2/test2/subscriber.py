import rclpy
from rclpy.node import Node

from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
import time


class MinimalSubscriber(Node):
    def __init__(self):
        super().__init__("minimal_subscriber")
        self.subscription = self.create_subscription(
            LaserScan, "/scan", self.listener_callback, 10
        )
        self.subscription  # prevent unused variable warning

        self.publisher = self.create_publisher(Twist, "/cmd_vel", 10)
        self.moveit()

    def listener_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.ranges)

        # In its Lidar-loop distancevalues below 2.0 are printed in a semi decreasing manner
        for x in msg.ranges:
            y = 2.0
            if x < y:
                y = x
                print(y)

    def move(self, linear, angular, duration):
        msg = Twist()
        msg.linear.x = linear
        msg.angular.z = angular
        start = time.time()

        while time.time() - start < duration:
            self.publisher.publish(msg)
            time.sleep(0.05)
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        self.publisher.publish(msg)
        time.sleep(0.2)

    def machsachen(self):
        print(LaserScan.range_min)

    def moveit(self):
        self.move(5.0, 0.0, 1.5)


def main(args=None):
    rclpy.init(args=args)

    minimal_subscriber = MinimalSubscriber()
    minimal_subscriber.machsachen()
    minimal_subscriber.moveit()

    rclpy.spin(minimal_subscriber)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
