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

        # Return success only after all planned actions have been executed successfully
        return True