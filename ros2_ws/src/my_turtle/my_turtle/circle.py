import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from geometry_msgs.msg import Twist


class Circle(Node):

    def __init__(self):
        super().__init__('circle')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.tick)
        self.speed = 0.5

    def tick(self):
        msg = Twist()
        msg.linear.x = self.speed
        msg.angular.z = 2.0
        self.speed += 0.01
        self.pub.publish(msg)


def main(args=None):
    try:
        with rclpy.init(args=args):
            rclpy.spin(Circle())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()