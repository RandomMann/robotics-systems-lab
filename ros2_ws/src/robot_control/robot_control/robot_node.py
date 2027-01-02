import rclpy
from geometry_msgs.msg import Point
from rclpy.node import Node
from robot_interfaces.srv import Move
from std_srvs.srv import Trigger


class RobotNode(Node):

    def __init__(self):
        super().__init__("robot_controller")

        self.position = (1, 1)
        self.carrying = False
        self.object_position = (1, 1)
        self.width = 8
        self.height = 6

        self.get_logger().info(f"Position is {self.position}")

        self.publisher = self.create_publisher(Point, "/robot/state", 10)
        self.timer = self.create_timer(1.0, self.publish_position)

        self.create_service(Trigger, "/robot/pick", self.pick_callback)
        self.create_service(Trigger, "/robot/place", self.place_callback)
        self.create_service(Move, "/robot/move", self.move_callback)

    def publish_position(self):
        msg = Point()
        msg.x = float(self.position[0])
        msg.y = float(self.position[1])
        msg.z = 0.0
        self.publisher.publish(msg)

    def pick_callback(
        self,
        request: Trigger.Request,
        response: Trigger.Response
    ) -> Trigger.Response:

        if self.carrying is False and self.object_position == self.position:
            self.carrying = True
            response.success = True
            response.message = "Pick successfully"
        else:
            response.success = False
            response.message = "Pick unsuccessfully"

        return response

    def place_callback(
        self,
        request: Trigger.Request,
        response: Trigger.Response
    ) -> Trigger.Response:

        if self.carrying is True:
            self.object_position = self.position
            self.carrying = False
            response.success = True
            response.message = "Place successfully"
        else:
            response.success = False
            response.message = "Place unsuccessfully"

        return response

    def move_callback(
        self,
        request: Move.Request,
        response: Move.Response
    ) -> Move.Response:

        x = request.x
        y = request.y

        if 0 <= x < self.width and 0 <= y < self.height:
            self.position = (x, y)

            if self.carrying is True:
                self.object_position = self.position

            response.success = True
            response.message = "Move successfully"
        else:
            response.success = False
            response.message = "Move unsuccessfully"

        return response


def main(args=None):
    rclpy.init(args=args)
    node = RobotNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()