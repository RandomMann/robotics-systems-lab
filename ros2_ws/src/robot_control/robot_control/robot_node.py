import rclpy
from rclpy.node import Node


class RobotNode(Node):

    def __init__(self):
        super().__init__("robot_controller")
        self.position = (1, 1)
        self.get_logger().info(f"Position is {self.position}")

def main(args=None):
    rclpy.init(args=args)
    node = RobotNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()