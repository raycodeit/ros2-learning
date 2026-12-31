import math

from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from nav_msgs.msg import OccupancyGrid
import numpy as np
import rclpy
from rclpy.qos import DurabilityPolicy, QoSProfile
from rclpy.time import Time
from tf2_ros import Buffer, TransformException, TransformListener

BLOCK = 5           # look at the map in blocks of 5 x 5 cells, 25 cm wide
TRIED_RADIUS = 0.4  # don't go back to within this distance, in meters


def find_edges(grid):
    """Return the open blocks that touch unseen ones and are clear of walls."""
    rows, cols = (n // BLOCK for n in grid.shape)
    blocks = grid[:rows * BLOCK, :cols * BLOCK].reshape(
        rows, BLOCK, cols, BLOCK)
    wall = (blocks > 50).any(axis=(1, 3))
    is_open = (blocks == 0).mean(axis=(1, 3)) > 0.5
    unseen = ~wall & ~is_open

    edges = []
    for r, c in np.argwhere(is_open):
        around = (slice(max(r - 1, 0), r + 2), slice(max(c - 1, 0), c + 2))
        if unseen[around].any() and not wall[around].any():
            edges.append((r, c))
    return edges


class Explorer(BasicNavigator):

    def __init__(self):
        super().__init__('explorer')
        self.map = None
        self.maps_seen = 0
        self.tried = []
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        qos = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self.create_subscription(OccupancyGrid, '/map', self.on_map, qos)

    def on_map(self, msg):
        self.map = msg
        self.maps_seen += 1

    def wait_for_maps(self, count):
        target = self.maps_seen + count
        while self.maps_seen < target:
            rclpy.spin_once(self, timeout_sec=0.5)

    def position(self):
        """Return the robot's (x, y) on the map."""
        while True:
            rclpy.spin_once(self, timeout_sec=0.1)
            try:
                t = self.tf_buffer.lookup_transform('map', 'base_link', Time())
                return t.transform.translation.x, t.transform.translation.y
            except TransformException:
                pass

    def next_goal(self):
        """Return the nearest edge we haven't tried, or None."""
        info = self.map.info
        grid = np.array(self.map.data, dtype=np.int8).reshape(
            info.height, info.width)
        here = self.position()
        size = BLOCK * info.resolution
        goals = [(float(info.origin.position.x + (c + 0.5) * size),
                  float(info.origin.position.y + (r + 0.5) * size))
                 for r, c in find_edges(grid)]
        goals = [g for g in goals
                 if all(math.dist(g, t) > TRIED_RADIUS for t in self.tried)]
        return min(goals, key=lambda g: math.dist(g, here), default=None)

    def drive_to(self, goal):
        pose = PoseStamped()
        pose.header.frame_id = 'map'
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.position.x, pose.pose.position.y = goal
        pose.pose.orientation.w = 1.0
        self.goToPose(pose)
        while not self.isTaskComplete():
            pass
        return self.getResult() == TaskResult.SUCCEEDED


def main():
    rclpy.init()
    robot = Explorer()
    robot.waitUntilNav2Active(localizer='robot_localization')  # no saved map
    robot.wait_for_maps(2)

    while (goal := robot.next_goal()) is not None:
        robot.tried.append(goal)
        ok = robot.drive_to(goal)
        x, y = goal
        print(f'({x:.1f}, {y:.1f})', 'reached' if ok else 'skipped')
        robot.wait_for_maps(2)  # let the map catch up
    print('nothing left to explore')
    rclpy.shutdown()


if __name__ == '__main__':
    main()
