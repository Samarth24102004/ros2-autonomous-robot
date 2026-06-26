import time

import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool, String


class ObstacleNode(Node):

    def __init__(self):
        super().__init__("obstacle_node")

        self.publisher = self.create_publisher(
            String,
            "/motor_cmd",
            10
        )

        self.subscription = self.create_subscription(
            Bool,
            "/ir_sensor",
            self.sensor_callback,
            10
        )

        self.get_logger().info("Obstacle Avoidance Started")

    def sensor_callback(self, msg):

        motor = String()

        if msg.data:

            self.get_logger().info("Obstacle Detected")

            motor.data = "stop"
            self.publisher.publish(motor)

            time.sleep(0.2)

            motor.data = "right"
            self.publisher.publish(motor)

            time.sleep(0.5)

            motor.data = "stop"
            self.publisher.publish(motor)

        else:

            motor.data = "forward"
            self.publisher.publish(motor)

            self.get_logger().info("Moving Forward")


def main(args=None):

    rclpy.init(args=args)

    node = ObstacleNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
