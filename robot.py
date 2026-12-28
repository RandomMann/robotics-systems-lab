class Robot:
    def __init__(self, name, position, env):
        # Initialize robot state and store a reference to the environment
        self.gripper_open = True
        self.name = name
        self.position = position
        self.environment = env
        self.carrying = False

    def move(self, target):

        # Check whether the target position is within the environment boundaries
        x, y = target
        if x < 0 or x >= self.environment.width or y < 0 or y >= self.environment.height:
            return False

        # Update the robot position
        self.position = target

        # Move the object together with the robot if it is being carried
        if self.carrying is True:
            self.environment.object_position = self.position
        return True


    def open_gripper(self):

        # Set the gripper state to open
        self.gripper_open = True

    def close_gripper(self):

        # Set the gripper state to closed
        self.gripper_open = False

    def pick(self):
        # Check the preconditions for picking up the object
        if (
            not self.carrying
            and self.gripper_open
            and self.position == self.environment.object_position
        ):
            # Close the gripper and update the carrying state
            self.close_gripper()
            self.carrying = True
            return True

        # Reject the action if any precondition is not satisfied
        return False    

    def place(self):

        # Release the object only if the robot is carrying it
        if self.carrying:
            self.open_gripper()
            self.carrying = False
            return True
        else:
            return False

    def get_state(self):

        # Return the current robot state as a dictionary
        return {

            "gripper_open": self.gripper_open, 
            "name": self.name, 
            "position": self.position,
            "carrying": self.carrying

            }