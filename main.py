from environment import Environment
from executor import Executor
from planner import Planner
from robot import Robot
import information_model


env = Environment(8, 6, (3, 2))
robot = Robot("Robot_01", (1, 1), env)
planner = Planner(env)
executor = Executor(robot)

"""plan = planner.create_plan((6, 4))
execution = executor.execute(plan)
print(plan)
print(execution)/tianmeng-liu/machine-learning-lab/robotics-systems-lab/main.py
{'gripper_open': True, 'name': 'Robot_01', 'position': (1, 1), 'carrying': False}
{'gripper_open': True, 'name': 'Robot_01', 'position': (5, 4), 'carrying': False}
False
print(robot.get_state())
print(env.object_position)"""

state = robot.get_state()
filename = "state.json"

information_model.save_state(state, filename)

loaded_state = information_model.load_state(filename)

print(state)
print(loaded_state)
print(state == loaded_state)