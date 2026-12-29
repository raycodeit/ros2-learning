import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from geometry_msgs.msg import Twist


class Circle(Node):

    def __init__(self):
        super().__init__('circle')
        self.declare_parameter('speed', 2.0)
        self.declare_parameter('turn_rate', 1.0)
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.tick)

    def tick(self):
        msg = Twist()
        msg.linear.x = self.get_parameter('speed').value
        msg.angular.z = self.get_parameter('turn_rate').value
        self.pub.publish(msg)


def main(args=None):
    try:
        with rclpy.init(args=args):
            rclpy.spin(Circle())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()