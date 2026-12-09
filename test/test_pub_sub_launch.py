
import unittest

import launch
import launch_ros.actions
import launch_testing
import pytest


@pytest.mark.launch_test
def generate_test_description():

    publisher = launch_ros.actions.Node(
        package='tf2_learning_py',
        executable='test_publisher',
        output='screen'
    )

    subscriber = launch_ros.actions.Node(
        package='tf2_learning_py',
        executable='test_subscriber',
        output='screen'
    )

    return (
        launch.LaunchDescription([
            publisher,
            subscriber,
            launch_testing.actions.ReadyToTest()
        ]),
        {
            'publisher': publisher,
            'subscriber': subscriber
        }
    )


class TestPublisherSubscriber(unittest.TestCase):

    def test_nodes_start(self, proc_info, publisher, subscriber):

        proc_info.assertWaitForStartup(
            process=publisher,
            timeout=10
        )

        proc_info.assertWaitForStartup(
            process=subscriber,
            timeout=10
        )

    def test_message_received(self, proc_output):

        proc_output.assertWaitFor(
            'Received: Hello from ROS 2 test!',
            timeout=10
        )
