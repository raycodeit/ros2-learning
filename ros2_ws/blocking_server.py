import rclpy
from rclpy.executors import ExternalShutdownException

from my_turtle.drive_server import DriveServer


def main():
    try:
        with rclpy.init():
            # No MultiThreadedExecutor here, so one thread does everything
            rclpy.spin(DriveServer())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()