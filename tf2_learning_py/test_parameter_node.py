
import rclpy
from rclpy.node import Node


class TestParameterNode(Node):

    def __init__(self):
        super().__init__('test_parameter_node')

        # Declare parameters with default values
        self.declare_parameter('robot_name', 'quadruped')
        self.declare_parameter('robot_speed', 1.5)
        self.declare_parameter('robot_enabled', True)

        self.get_logger().info('Parameter testing node started!')

        self.get_logger().info(
            f"Robot name: {self.get_parameter('robot_name').value}"
        )

        self.get_logger().info(
            f"Robot speed: {self.get_parameter('robot_speed').value}"
        )

        self.get_logger().info(
            f"Robot enabled: {self.get_parameter('robot_enabled').value}"
        )


def main(args=None):

    rclpy.init(args=args)

    node = TestParameterNode()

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
