
import unittest

import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter


class TestRobotParameters(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        rclpy.init()

    @classmethod
    def tearDownClass(cls):
        if rclpy.ok():
            rclpy.shutdown()

    def test_robot_parameters(self):

        node = Node('test_robot_parameters')

        try:
            # Declare parameters
            node.declare_parameter('robot_name', 'quadruped')
            node.declare_parameter('robot_speed', 1.5)
            node.declare_parameter('robot_enabled', True)

            # Check default values
            self.assertEqual(
                node.get_parameter('robot_name').value,
                'quadruped'
            )

            self.assertEqual(
                node.get_parameter('robot_speed').value,
                1.5
            )

            self.assertEqual(
                node.get_parameter('robot_enabled').value,
                True
            )

            # Update parameters
            node.set_parameters([
                Parameter(
                    'robot_name',
                    Parameter.Type.STRING,
                    'my_quadruped'
                ),
                Parameter(
                    'robot_speed',
                    Parameter.Type.DOUBLE,
                    2.5
                ),
                Parameter(
                    'robot_enabled',
                    Parameter.Type.BOOL,
                    False
                )
            ])

            # Check updated values
            self.assertEqual(
                node.get_parameter('robot_name').value,
                'my_quadruped'
            )

            self.assertEqual(
                node.get_parameter('robot_speed').value,
                2.5
            )

            self.assertEqual(
                node.get_parameter('robot_enabled').value,
                False
            )

        finally:
            node.destroy_node()


if __name__ == '__main__':
    unittest.main()
