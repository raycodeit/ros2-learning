#!/usr/bin/env python3
import math

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data

from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


class Avoider(Node):

    def __init__(self):
        super().__init__('avoider')
        self.declare_parameter('stop_distance', 0.6)
        self.pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.sub = self.create_subscription(
            LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, scan):
        # Keep only valid readings within 45 degrees of straight ahead
        ahead = [
            r for i, r in enumerate(scan.ranges)
            if abs(scan.angle_min + i * scan.angle_increment) < math.radians(45)
            and scan.range_min < r < scan.range_max]
        blocked = min(ahead, default=math.inf) < self.get_parameter('stop_distance').value

        msg = Twist()
        msg.linear.x = 0.0 if blocked else 0.3
        msg.angular.z = 0.8 if blocked else 0.0
        self.pub.publish(msg)


def main(args=None):
    try:
        with rclpy.init(args=args):
            rclpy.spin(Avoider())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()