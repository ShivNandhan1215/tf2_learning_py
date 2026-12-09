
import rclpy
from rclpy.node import Node
from rclpy.time import Time
from tf2_ros import Buffer, TransformException, TransformListener


class MyTF2Listener(Node):

    def __init__(self):
        super().__init__('my_tf2_listener')

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(
            self.tf_buffer, self
        )

        self.timer = self.create_timer(
            1.0, self.lookup_transform
        )

    def lookup_transform(self):

        try:
            transform = self.tf_buffer.lookup_transform(
                'world',
                'my_robot',
                Time()
            )

            translation = transform.transform.translation

            self.get_logger().info(
                f'Robot Position: '
                f'x={translation.x:.2f}, '
                f'y={translation.y:.2f}, '
                f'z={translation.z:.2f}'
            )

        except TransformException as ex:
            self.get_logger().warn(
                f'Could not transform: {ex}'
            )


def main(args=None):
    rclpy.init(args=args)

    node = MyTF2Listener()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
