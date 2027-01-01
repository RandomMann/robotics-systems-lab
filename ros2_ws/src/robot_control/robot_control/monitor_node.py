import rclpy
from geometry_msgs.msg import Point
from rclpy.node import Node


class MonitorNode(Node):

    def __init__(self) -> None:

        super().__init__("robot_monitor")
        self.position = None

        self.subscriber = self.create_subscription(Point, "/robot/state", self.position_callback, 10)

    def position_callback(self, msg:Point):

        self.position = [msg.x, msg.y, msg.z]

        self.get_logger().info(f"Position: {self.position}")


def main(args=None):
    rclpy.init(args=args)
    node = MonitorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

