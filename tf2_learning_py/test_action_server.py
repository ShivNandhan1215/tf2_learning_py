
"""Action server for the CountUntil action."""

import time

from action_tutorials_interfaces.action import CountUntil

import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node


class TestActionServer(Node):
    """Implement the CountUntil action server."""

    def __init__(self):
        """Initialize the action server."""
        super().__init__('test_action_server')

        self.callback_group = ReentrantCallbackGroup()

        self.action_server = ActionServer(
            self,
            CountUntil,
            '/count_until_test',
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback,
            callback_group=self.callback_group
        )

        self.get_logger().info(
            'Count Until action server is ready!'
        )

    def goal_callback(self, goal_request):
        """Accept incoming action goals."""
        self.get_logger().info(
            f'Received goal: {goal_request.target_number}'
        )

        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        """Accept cancellation requests."""
        self.get_logger().info('Received cancel request')

        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):
        """Execute the counting action and publish feedback."""
        result = CountUntil.Result()
        feedback = CountUntil.Feedback()

        target = goal_handle.request.target_number

        for number in range(1, target + 1):

            if goal_handle.is_cancel_requested:

                goal_handle.canceled()
                result.final_count = number - 1

                self.get_logger().info(
                    f'Goal canceled at: {result.final_count}'
                )

                return result

            feedback.current_count = number
            goal_handle.publish_feedback(feedback)

            self.get_logger().info(
                f'Counting: {number}'
            )

            time.sleep(0.2)

        goal_handle.succeed()

        result.final_count = target

        self.get_logger().info(
            f'Final result: {result.final_count}'
        )

        return result


def main(args=None):
    """Start the CountUntil action server."""
    rclpy.init(args=args)

    node = TestActionServer()

    executor = MultiThreadedExecutor(num_threads=2)
    executor.add_node(node)

    try:
        executor.spin()

    except KeyboardInterrupt:
        pass

    finally:
        executor.shutdown()
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
