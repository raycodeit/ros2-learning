import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from my_interfaces.action import DriveTo

def main(args=None):
    with rclpy.init(args=args):
        node = Node('drive_box_client')
        client = ActionClient(node, DriveTo, 'drive_to')
        while not client.wait_for_server(timeout_sec=1.0):
            node.get_logger().info('waiting for drive_to...')

        corners = [(8.0, 3.0), (8.0, 8.0), (3.0, 8.0), (3.0, 3.0)]
        for x,y in corners:
            goal = DriveTo.Goal()
            goal.x = x
            goal.y = y

            # First wait: was the goal accepted?
            future = client.send_goal_async(goal)
            rclpy.spin_until_future_complete(node, future)
            goal_handle = future.result()
            if not goal_handle.accepted:
                node.get_logger().info('goal was rejected')
                return
            node.get_logger().info('goal accepted, driving...')

            # Second wait: has it finished?
            result_future = goal_handle.get_result_async()
            rclpy.spin_until_future_complete(node, result_future)
            result = result_future.result().result
            node.get_logger().info(f'final distance: {result.final_distance:.2f}')


                

if __name__ == '__main__':
    main()