# Robotics Systems Lab

Research-oriented experiments in robotic systems, task planning, mathematical optimization, and autonomous decision-making.

The project develops a modular robotic system incrementally, from a standalone Python prototype to ROS 2 communication and BDI-supported LLM task planning.

## Current implementation

### Pure Python prototype

A pick-and-place system in a simplified 2D grid.

- Rule-based task planning and modular action execution
- Preconditions, boundary checks, post-action verification, and failure handling
- JSON state persistence and XML robot capability descriptions
- Manual validation, including fault injection

### ROS 2 prototype

An initial ROS 2 Jazzy package (`robot_control`) implemented with `rclpy` and `ament_python`.

- Custom `RobotNode` derived from `rclpy.node.Node`
- Node initialization and local robot position state
- ROS 2 logging and event processing
- Console entry point, package metadata, and workspace build configuration
- Manual startup and node discovery verified on Ubuntu 24.04 with ROS 2 Jazzy

The ROS 2 node is currently a standalone prototype. Robot-state topics, task execution interfaces, and integration with the pure Python system are planned, not yet implemented.

## Structure

```text
environment.py        # Environment state
robot.py              # Robot state and actions
planner.py            # Task plan generation
executor.py           # Execution and verification
information_model.py  # JSON persistence and XML parsing
robot_model.xml       # Robot capabilities
state.json            # Stored example state
main.py               # Pure Python system demonstration
ros2_ws/
├── .gitignore
└── src/
    └── robot_control/
        ├── robot_control/
        │   ├── __init__.py
        │   └── robot_node.py
        ├── resource/
        ├── test/
        ├── package.xml
        ├── setup.cfg
        └── setup.py
```

ROS 2 build, install, and log directories are generated locally and excluded from version control.

## Usage

### Pure Python prototype

Run from the repository root with Python 3 (no external dependencies):

```bash
python3 main.py
```

The demo executes a pick-and-place task, reads the XML model, and compares the live robot state with a stored JSON snapshot. The snapshot is not automatically updated.

### ROS 2 prototype

Requirements: Ubuntu 24.04, ROS 2 Jazzy, Python 3.12, and colcon.

From the repository root:

```bash
source /opt/ros/jazzy/setup.bash
cd ros2_ws
colcon build --symlink-install
source install/setup.bash
ros2 run robot_control robot_node
```

Expected log message (timestamp omitted):

```text
[INFO] [robot_controller]: Position is (1, 1)
```

In a second terminal, source ROS 2 and inspect the running node:

```bash
source /opt/ros/jazzy/setup.bash
ros2 node list
ros2 node info /robot_controller
```

The node is listed as `/robot_controller`. Press Ctrl+C in the first terminal to stop it.

## Roadmap

- [x] Modular Python pick-and-place prototype
- [x] JSON state persistence and XML capability model
- [x] Basic ROS 2 node and package
- [ ] Robot-state publication and subscription via ROS 2 topics
- [ ] ROS 2 service interfaces and system integration
- [ ] MCP integration and BDI-supported LLM task planning
- [ ] Mathematical optimization and experimental evaluation
- [ ] Robust shutdown handling and automated testing

## Research direction

The project is a learning and reproduction-oriented implementation inspired by *Belief-Desire-Intention AI Agents for Dynamic and Reconfigurable Robot Modules* and *Sequence Planning for Modular Robot Systems with BDI-supported Large Language Models*. The current prototypes are simplified learning implementations, not completed reproductions of the papers.
