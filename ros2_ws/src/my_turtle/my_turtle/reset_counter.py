import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from std_srvs.srv import Trigger


class ResetCounter(Node):

    def __init__(self):
        super().__init__('reset_counter')
        self.count = 0
        self.create_timer(1.0, self.tick)
        self.srv = self.create_service(Trigger, 'reset_count', self.on_reset)

    def tick(self):
        self.count += 1

    def on_reset(self, request, response):
        response.success = True
        response.message = f'count was {self.count}'
        self.count = 0
        return response


def main(args=None):
    try:
        with rclpy.init(args=args):
            rclpy.spin(ResetCounter())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()