from environment import Environment
from robot import Robot

env = Environment(8, 6, (3, 2))
robot = Robot("Robot_01", (1, 1), env)

print(robot.move((3, 2)))
print(robot.move((7, 5)))
print(robot.move((8, 6)))
print(robot.move((-1, 2)))
print(robot.position)
