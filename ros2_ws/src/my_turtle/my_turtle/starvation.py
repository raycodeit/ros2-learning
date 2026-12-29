import sys
import time

import rclpy
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup
from rclpy.executors import (
    ExternalShutdownException, MultiThreadedExecutor, SingleThreadedExecutor)
from rclpy.node import Node


class Starvation(Node):

    def __init__(self):
        super().__init__('starvation')
        self.last = time.monotonic()
        self.worst = 0.0
        self.create_timer(
            0.01, self.control, callback_group=MutuallyExclusiveCallbackGroup())
        self.create_timer(
            1.0, self.slow_work, callback_group=MutuallyExclusiveCallbackGroup())
        self.create_timer(3.0, self.report)

    def control(self):              # should run every 10 ms
        now = time.monotonic()
        self.worst = max(self.worst, now - self.last)
        self.last = now

    def slow_work(self):            # stands in for a file write or slow request
        time.sleep(0.3)

    def report(self):
        self.get_logger().info(f'longest gap: {self.worst * 1000:.0f} ms')
        self.worst = 0.0


def main():
    threaded = '--threads' in sys.argv
    try:
        with rclpy.init():
            executor = MultiThreadedExecutor() if threaded else SingleThreadedExecutor()
            executor.add_node(Starvation())
            executor.spin()
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()