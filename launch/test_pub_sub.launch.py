
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    publisher = Node(
        package='tf2_learning_py',
        executable='test_publisher',
        name='test_publisher',
        output='screen'
    )

    subscriber = Node(
        package='tf2_learning_py',
        executable='test_subscriber',
        name='test_subscriber',
        output='screen'
    )

    return LaunchDescription([
        publisher,
        subscriber
    ])
