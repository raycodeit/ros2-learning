import time

import rclpy
from rclpy.action import ActionServer, CancelResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import ExternalShutdownException, MultiThreadedExecutor
from rclpy.node import Node

from geometry_msgs.msg import Twist
from my_interfaces.action import DriveTo
from my_turtle.steering import drive_command
from turtlesim_msgs.msg import Pose


class DriveServer(Node):

    def __init__(self):
        super().__init__('drive_server')
        group = ReentrantCallbackGroup()
        self.pose = None
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.sub = self.create_subscription(
            Pose, '/turtle1/pose', self.on_pose, 10, callback_group=group)
        self.server = ActionServer(
            self, DriveTo, 'drive_to', self.execute,
            cancel_callback=lambda goal: CancelResponse.ACCEPT,
            callback_group=group)

    def on_pose(self, pose):
        self.pose = pose

    def execute(self, goal_handle):
        goal = goal_handle.request
        result = DriveTo.Result()
        while rclpy.ok():
            if self.pose is None:          # no position received yet
                time.sleep(0.05)
                continue
            pose = self.pose
            linear, angular, distance = drive_command(
                pose.x, pose.y, pose.theta, goal.x, goal.y)
            result.final_distance = distance

            if goal_handle.is_cancel_requested:
                self.pub.publish(Twist())  # all zeros: stop
                goal_handle.canceled()
                return result
            if distance < 0.1:
                self.pub.publish(Twist())
                goal_handle.succeed()
                return result

            cmd = Twist()
            cmd.linear.x, cmd.angular.z = linear, angular
            self.pub.publish(cmd)

            goal_handle.publish_feedback(DriveTo.Feedback(distance_left=distance))
            time.sleep(0.05)
        return result


def main(args=None):
    try:
        with rclpy.init(args=args):
            rclpy.spin(DriveServer(), executor=MultiThreadedExecutor())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()