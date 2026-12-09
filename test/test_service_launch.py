
"""Integration tests for the AddTwoInts service."""

import unittest

from example_interfaces.srv import AddTwoInts

import launch

import launch_ros.actions

import launch_testing

import pytest

import rclpy


@pytest.mark.launch_test
def generate_test_description():
    """Launch the AddTwoInts service server for integration testing."""
    service_server = launch_ros.actions.Node(
        package='tf2_learning_py',
        executable='test_service_server',
        output='screen'
    )

    return (
        launch.LaunchDescription([
            service_server,
            launch_testing.actions.ReadyToTest()
        ]),
        {
            'service_server': service_server
        }
    )


class TestAddTwoIntsService(unittest.TestCase):
    """Test the AddTwoInts service."""

    @classmethod
    def setUpClass(cls):
        """Initialize ROS 2 before running tests."""
        rclpy.init()

    @classmethod
    def tearDownClass(cls):
        """Shut down ROS 2 after testing."""
        if rclpy.ok():
            rclpy.shutdown()

    def test_add_two_ints(self, service_server):
        """Send a request and verify the sum."""
        node = rclpy.create_node('test_service_client')

        try:
            client = node.create_client(
                AddTwoInts,
                '/add_two_ints'
            )

            self.assertTrue(
                client.wait_for_service(timeout_sec=10),
                'Service did not become available'
            )

            request = AddTwoInts.Request()
            request.a = 10
            request.b = 20

            future = client.call_async(request)

            rclpy.spin_until_future_complete(
                node,
                future,
                timeout_sec=10
            )

            self.assertTrue(future.done())
            self.assertEqual(future.result().sum, 30)

        finally:
            node.destroy_node()
