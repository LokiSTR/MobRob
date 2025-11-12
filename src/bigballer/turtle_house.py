#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time


class TurtleHouse(Node):
    def __init__(self):
        super().__init__("turtle_house")
        self.cmd_pub = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        time.sleep(1)  # wait for turtlesim node

        self.get_logger().info("Mal ma in einem RUN")
        self.draw_house()
        self.get_logger().info("Fertig")
        rclpy.shutdown()

    # self parameter is needed to access cmd_pub (Publisher/Subscriber)
    def move(self, linear, angular, duration):
        # move with specified linear and angular velocity and start time
        msg = Twist()
        msg.linear.x = linear
        msg.angular.z = angular
        start = time.time()

        # publish for the specified duration
        while time.time() - start < duration:
            self.cmd_pub.publish(msg)
            time.sleep(0.05)

        # stop movement
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        self.cmd_pub.publish(msg)
        time.sleep(0.2)

    def draw_house(self):

        self.move(1.0, 0.0, 1.5)  # bottom
        self.move(0.0, 1.2, 1.25)  # turn left

        self.move(1.0, 0.0, 1.5)  # left wall
        self.move(0.0, -1.2, 1.1)  # turn right

        self.move(1.0, 0.0, 1.5)  # roof right
        self.move(0.0, -1.2, 1.1)  # turn down right

        self.move(1.0, 0.0, 1.5)  # right wall
        self.move(0.0, 2.4, 0.9)  # sharp inside turn

        self.move(1.1, 0.0, 1.2)  # diagonal inside
        self.move(0.0, 2.4, 0.8)  # roof turn

        self.move(1.0, 0.0, 1.3)  # finish roof


def main(args=None):
    rclpy.init(args=args)
    node = TurtleHouse()
    rclpy.spin(node)


if __name__ == "__main__":
    main()
