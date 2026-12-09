
"""Integration tests for the CountUntil action server."""

import unittest

from action_tutorials_interfaces.action import CountUntil

import launch

import launch_ros.actions

import launch_testing

import pytest

import rclpy
from rclpy.action import ActionClient


@pytest.mark.launch_test
def generate_test_description():
    """Launch the CountUntil action server for integration testing."""
    action_server = launch_ros.actions.Node(
        package='tf2_learning_py',
        executable='test_action_server',
        output='screen'
    )

    return (
        launch.LaunchDescription([
            action_server,
            launch_testing.actions.ReadyToTest()
        ]),
        {
            'action_server': action_server
        }
    )


class TestCountUntilAction(unittest.TestCase):
    """Test the CountUntil action server."""

    @classmethod
    def setUpClass(cls):
        """Initialize ROS 2 before running tests."""
        rclpy.init()

    @classmethod
    def tearDownClass(cls):
        """Shut down ROS 2 after testing."""
        if rclpy.ok():
            rclpy.shutdown()

    def test_count_until_action(self, action_server):
        """Send a goal and verify the final count."""
        node = rclpy.create_node('test_action_client')

        try:
            client = ActionClient(
                node,
                CountUntil,
                '/count_until_test'
            )

            self.assertTrue(
                client.wait_for_server(timeout_sec=10),
                'Action server did not become available'
            )

            goal = CountUntil.Goal()
            goal.target_number = 5

            future = client.send_goal_async(
                goal,
                feedback_callback=lambda feedback:
                    node.get_logger().info(
                        f'Feedback: {feedback.feedback.current_count}'
                    )
            )

            rclpy.spin_until_future_complete(
                node,
                future,
                timeout_sec=10
            )

            self.assertTrue(future.done())
            goal_handle = future.result()

            self.assertTrue(goal_handle.accepted)

            result_future = goal_handle.get_result_async()

            rclpy.spin_until_future_complete(
                node,
                result_future,
                timeout_sec=10
            )

            self.assertTrue(result_future.done())

            result = result_future.result()

            self.assertEqual(result.status, 4)
            self.assertEqual(result.result.final_count, 5)

        finally:
            node.destroy_node()
