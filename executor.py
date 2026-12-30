from robot import Robot


class Executor:

    def __init__(self, robot: Robot):

        # Store a reference to the robot instance
        self.robot = robot

    def execute(self, plan: list):

        # Iterate through the planned actions in sequential order
        for step in plan:
            # Identify the action type and call the corresponding robot method
            if step["action"] == "move":
                result = self.robot.move(step["target"])
            elif step["action"] == "pick":
                result = self.robot.pick()
            elif step["action"] == "place":
                result = self.robot.place()
            else:
                # Terminate execution if the action is unknown
                return False

            # Abort the entire plan if the current action fails
            if not result:
                return False

            if not self.verify(step):
                return False

        # Return success only after all planned actions have been executed successfully
        return True

    def verify(self, step: dict) -> bool:

        # Retrieve the current robot and object states
        robot_state = self.robot.get_state()
        object_position = self.robot.environment.object_position

        if step["action"] == "move":

            # Check whether the robot has reached the target position
            if robot_state["position"] != step["target"]:
                return False

            # Verify that the object follows the robot when being carried
            if robot_state["carrying"]:
                return object_position == robot_state["position"]

            return True

        elif step["action"] == "pick":

            # Verify successful grasping and the object position
            return (
                not robot_state["gripper_open"]
                and robot_state["carrying"]
                and robot_state["position"] == object_position
            )

        elif step["action"] == "place":

            # Verify successful release and the object position
            return (
                robot_state["gripper_open"]
                and not robot_state["carrying"]
                and robot_state["position"] == object_position
            )

        else:
            # Reject unknown actions
            return False    

