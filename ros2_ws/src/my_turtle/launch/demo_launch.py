from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('speed', default_value='2.0'),
        Node(package='turtlesim', executable='turtlesim_node', name='turtlesim'),
        Node(
            package='my_turtle',
            executable='circle',
            name='circle',
            output='screen',
            parameters=[{
                'speed': LaunchConfiguration('speed'),
                'turn_rate': 1.0,
            }],
        ),
        Node(
            package='my_turtle',
            executable='circle',
            name='circle_leo',
            remappings=[('/turtle1/cmd_vel', '/leo/cmd_vel')],
        ),
    ])