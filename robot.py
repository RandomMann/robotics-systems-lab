class Robot:
    def __init__(self, name, position):
        self.gripper_open = True
        self.name = name
        self.position = position

    def move(self, target):

        self.position = target	

    def open_gripper(self):

        self.gripper_open = True

    def close_gripper(self):

        self.gripper_open = False

    def get_state(self):

        return {
            "gripper_open": self.gripper_open, 
            "name": self.name, 
            "position": self.position
            }

robot = Robot("Robot_01", (1, 1))

print(robot.get_state())

robot.move((3, 2))
robot.close_gripper()

print(robot.get_state())

robot.open_gripper()

print(robot.get_state())




