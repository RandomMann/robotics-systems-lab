from environment import Environment
from executor import Executor
from planner import Planner
from robot import Robot

env = Environment(8, 6, (3, 2))
robot = Robot("Robot_01", (1, 1), env)
planner = Planner(env)
executor = Executor(robot)

plan = planner.create_plan((6, 4))
execution = executor.execute(plan)
print(plan)
print(execution)
print(robot.get_state())
print(env.object_position)