import rclpy
from rclpy.node import Node
from std_msgs.msg import String

from .motor_driver import *


class MotorNode(Node):

    def __init__(self):
        super().__init__("motor_node")

        stop()

        self.subscription = self.create_subscription(
            String,
            "/motor_cmd",
            self.motor_callback,
            10
        )

        self.get_logger().info("Motor Node Started")

    def motor_callback(self, msg):

        cmd = msg.data.strip().lower()

        self.get_logger().info(f"Received: {cmd}")

        if cmd == "forward":
            forward()

        elif cmd == "backward":
            backward()

        elif cmd == "left":
            left()

        elif cmd == "right":
            right()

        elif cmd == "stop":
            stop()

        else:
            self.get_logger().warn(f"Unknown command: {cmd}")


def main(args=None):

    rclpy.init(args=args)

    node = MotorNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        stop()
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
