import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger


class ClientNode(Node):
    def __init__(self):
        super().__init__("robot_client")
        self.client = self.create_client(Trigger, "/robot/pick")
        while not self.client.wait_for_service(timeout_sec=1.0):
            print("Service is not ready")

        print("Service is ready") 


    def send_request(self):
        request = Trigger.Request()
        future = self.client.call_async(request) 
        rclpy.spin_until_future_complete(self, future)
        self.response = future.result()
        return self.response


def main(args=None):
    rclpy.init(args=args)
    node = ClientNode()
    result = node.send_request()
    print(result.success, result.message)
    node.destroy_node()
    rclpy.shutdown()
    



