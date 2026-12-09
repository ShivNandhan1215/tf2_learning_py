
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class TestPublisher(Node):

    def __init__(self):
        super().__init__('test_publisher')

        self.publisher = self.create_publisher(
            String,
            '/test_topic',
            10
        )

        self.timer = self.create_timer(
            1.0,
            self.publish_message
        )

    def publish_message(self):
        msg = String()
        msg.data = 'Hello from ROS 2 test!'
        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = TestPublisher()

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
