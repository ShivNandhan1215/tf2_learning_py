
"""Service server for adding two integers."""

from example_interfaces.srv import AddTwoInts

import rclpy
from rclpy.node import Node


class TestServiceServer(Node):
    """Implement the AddTwoInts service server."""

    def __init__(self):
        """Initialize the service server."""
        super().__init__('test_service_server')

        self.service = self.create_service(
            AddTwoInts,
            '/add_two_ints',
            self.add_callback
        )

        self.get_logger().info('Add Two Ints service is ready!')

    def add_callback(self, request, response):
        """Calculate and return the sum of two integers."""
        response.sum = request.a + request.b

        self.get_logger().info(
            f'{request.a} + {request.b} = {response.sum}'
        )

        return response


def main(args=None):
    """Start the AddTwoInts service server."""
    rclpy.init(args=args)
    node = TestServiceServer()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
