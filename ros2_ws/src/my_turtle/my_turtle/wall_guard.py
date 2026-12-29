import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from geometry_msgs.msg import Twist
from turtlesim_msgs.msg import Pose


class WallGuard(Node):

    def __init__(self):
        super().__init__('wall_guard')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.sub = self.create_subscription(
            Pose, '/turtle1/pose', self.on_pose, 10)

    def on_pose(self, pose):
        near_wall = not (2.0 < pose.x < 9.0 and 2.0 < pose.y < 9.0)
        msg = Twist()
        msg.linear.x = 1.0 if near_wall else 2.0
        msg.angular.z = 1.5 if near_wall else 0.0
        self.pub.publish(msg)


def main(args=None):
    try:
        with rclpy.init(args=args):
            rclpy.spin(WallGuard())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()