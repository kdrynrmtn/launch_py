import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'params.yaml'
    )

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')

    return LaunchDescription([
        DeclareLaunchArgument('hiz1', default_value='1.0'),
        DeclareLaunchArgument('hiz2', default_value='0.5'),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt1',
            name='turtlesim'
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt1',
            name='daire_param',
            parameters=[config, {'linear_x': hiz1}]
        ),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt2',
            name='turtlesim'
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            name='daire_param',
            parameters=[config, {'linear_x': hiz2}]
        )
    ])
