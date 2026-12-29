import rclpy
from rclpy.node import Node

from turtlesim_msgs.srv import SetPen


def main(args=None):
    with rclpy.init(args=args):
        node = Node('pen_client')
        client = node.create_client(SetPen, '/turtle1/set_pen')
        while not client.wait_for_service(timeout_sec=1.0):
            node.get_logger().info('waiting for /turtle1/set_pen...')

        request = SetPen.Request()
        request.r, request.g, request.b = 255, 90, 60
        request.width = 6

        future = client.call_async(request)
        rclpy.spin_until_future_complete(node, future)
        node.get_logger().info('pen changed')


if __name__ == '__main__':
    main()