import time
import unittest

from geometry_msgs.msg import Twist
from launch import LaunchDescription
from launch_ros.actions import LifecycleNode
import launch_testing.actions
import rclpy


def generate_test_description():
    return LaunchDescription([
        LifecycleNode(
            package='speed_limiter', executable='speed_limiter',
            name='speed_limiter', namespace='', autostart=True,
            parameters=[{'max_linear': 0.5}]),
        launch_testing.actions.ReadyToTest(),
    ])


class TestLimiter(unittest.TestCase):

    def setUp(self):
        rclpy.init()
        self.node = rclpy.create_node('test_limiter')
        self.received = []
        self.pub = self.node.create_publisher(Twist, 'cmd_vel_raw', 10)
        self.sub = self.node.create_subscription(
            Twist, 'cmd_vel', self.received.append, 10)

    def tearDown(self):
        self.node.destroy_node()
        rclpy.shutdown()

    def wait_for(self, condition, publish=None, timeout=10.0):
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if publish is not None:
                self.pub.publish(publish)
            rclpy.spin_once(self.node, timeout_sec=0.05)
            if self.received and condition(self.received[-1]):
                return True
        return False

    def test_limits_speed_then_stops_when_commands_stop(self):
        fast = Twist()
        fast.linear.x = 3.0
        self.assertTrue(self.wait_for(lambda m: m.linear.x == 0.5, fast))
        self.assertTrue(self.wait_for(lambda m: m.linear.x == 0.0))