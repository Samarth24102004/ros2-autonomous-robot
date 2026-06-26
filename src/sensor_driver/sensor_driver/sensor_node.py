import rclpy
from rclpy.node import Node

from std_msgs.msg import Bool

from .ir_driver import obstacle_detected


class SensorNode(Node):

    def __init__(self):
        super().__init__("sensor_node")

        self.publisher = self.create_publisher(
            Bool,
            "/ir_sensor",
            10
        )

        self.timer = self.create_timer(
            0.1,
            self.publish_sensor
        )

        self.get_logger().info("IR Sensor Node Started")

    def publish_sensor(self):

        msg = Bool()
        msg.data = obstacle_detected()

        self.publisher.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = SensorNode()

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
