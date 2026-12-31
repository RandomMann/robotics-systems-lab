import information_model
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

state = robot.get_state()
filename = "state.json"

model = information_model.load_robot_model("robot_model.xml")

print(model)
print(model["name"])
print(model["actions"][0]["name"])
loaded_state = information_model.load_state(filename)

print(state)
print(loaded_state)
print(state == loaded_state)