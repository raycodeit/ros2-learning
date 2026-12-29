import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data

from turtlesim_msgs.msg import Pose


class PoseLogger(Node):

    def __init__(self):
        super().__init__('pose_logger')
        self.sub = self.create_subscription(
            Pose, '/turtle1/pose', self.on_pose, qos_profile_sensor_data)

    def on_pose(self, pose):
        self.get_logger().info(
            f'x={pose.x:.2f} y={pose.y:.2f}', throttle_duration_sec=1.0)



def main(args=None):
    try:
        with rclpy.init(args=args):
            rclpy.spin(PoseLogger())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()