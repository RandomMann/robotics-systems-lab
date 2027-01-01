import rclpy
from geometry_msgs.msg import Point
from rclpy.node import Node


class RobotNode(Node):

    def __init__(self):
        super().__init__("robot_controller")
        self.position = (1, 1)
        self.get_logger().info(f"Position is {self.position}")
        self.publisher = self.create_publisher(Point, "/robot/state", 10)
        self.timer = self.create_timer(1.0, self.publish_position)

    def publish_position(self):
        msg = Point()
        msg.x = float(self.position[0])
        msg.y = float(self.position[1])
        msg.z = 0.0  
        self.publisher.publish(msg)
        

def main(args=None):
    rclpy.init(args=args)
    node = RobotNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()