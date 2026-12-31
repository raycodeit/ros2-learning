from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy


def pose(navigator, x, y):
    p = PoseStamped()
    p.header.frame_id = 'map'
    p.header.stamp = navigator.get_clock().now().to_msg()
    p.pose.position.x = x
    p.pose.position.y = y
    p.pose.orientation.w = 1.0
    return p


def main():
    rclpy.init()
    navigator = BasicNavigator()
    navigator.setInitialPose(pose(navigator, -2.0, -0.5))
    navigator.waitUntilNav2Active()

    navigator.goToPose(pose(navigator, 0.5, -0.5))
    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        if feedback:
            print(f'{feedback.distance_remaining:.2f} m to go')

    if navigator.getResult() == TaskResult.SUCCEEDED:
        print('arrived')
    else:
        print('did not get there')
    rclpy.shutdown()


if __name__ == '__main__':
    main()