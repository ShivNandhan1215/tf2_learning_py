
from geometry_msgs.msg import TransformStamped
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster


class MyTF2Broadcaster(Node):

    def __init__(self):
        super().__init__('my_tf2_broadcaster')

        self.br = TransformBroadcaster(self)

        self.timer = self.create_timer(
            0.1, self.broadcast_transform
        )

    def broadcast_transform(self):
        transform = TransformStamped()

        transform.header.stamp = self.get_clock().now().to_msg()
        transform.header.frame_id = 'world'
        transform.child_frame_id = 'my_robot'

        transform.transform.translation.x = 2.0
        transform.transform.translation.y = 1.0
        transform.transform.translation.z = 0.0

        transform.transform.rotation.x = 0.0
        transform.transform.rotation.y = 0.0
        transform.transform.rotation.z = 0.0
        transform.transform.rotation.w = 1.0

        self.br.sendTransform(transform)


def main(args=None):
    rclpy.init(args=args)

    node = MyTF2Broadcaster()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
