from launch import LaunchDescription
from launch_ros.actions import ComposableNodeContainer
from launch_ros.descriptions import ComposableNode


def generate_launch_description():
    return LaunchDescription([
        ComposableNodeContainer(
            name='drive_container', namespace='',
            package='rclcpp_components', executable='component_container',
            composable_node_descriptions=[
                ComposableNode(
                    package='speed_limiter',
                    plugin='speed_limiter::Limiter',
                    name='speed_limiter',
                    parameters=[{'max_linear': 1.0}],
                    remappings=[('cmd_vel', '/turtle1/cmd_vel')],
                    extra_arguments=[{'use_intra_process_comms': True}],
                ),
            ]),
    ])