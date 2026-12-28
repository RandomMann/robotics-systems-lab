# Robotics Systems Lab

A collection of research-oriented implementations and experiments in robotic systems, mathematical optimization, task planning, and autonomous decision-making.

## Focus areas

- Modular robotic software and system architecture
- Mathematical optimization and numerical methods
- Task and motion planning
- Simulation, testing, and system integration

## Current implementation: Pick-and-place task planning

The current prototype is a standalone Python system that plans and executes a pick-and-place task in a simplified two-dimensional grid environment. It separates task planning from action execution and robot state management.

### Features

- Shared environment state and robot state management
- Rule-based generation of sequential pick-and-place plans with dynamic target coordinates
- Movement boundary checks and action precondition checks
- Sequential action execution with Boolean success/failure feedback
- Early termination when an action fails or is unknown
- State reporting after execution

### Project structure

```text
robotics-systems-lab/
├── environment.py   # Grid dimensions and object position
├── robot.py         # Robot state, actions, and precondition checks
├── planner.py       # Rule-based task plan generation
├── executor.py      # Action dispatch and failure handling
└── main.py          # Module integration and demonstration
```

The planner reads the object position from the environment and generates an ordered list of action descriptions. The executor interprets the plan and calls the robot's action methods. Both the planner and the robot access the same environment instance.

### Getting started

The current prototype requires Python 3 and has no third-party runtime dependencies.

```bash
git clone https://github.com/RandomMann/robotics-systems-lab.git
cd robotics-systems-lab
python3 main.py
```

The demonstration initializes an 8 × 6 grid, a robot at `(1, 1)`, and an object at `(3, 2)`. The objective is to relocate the object to `(6, 4)`.

Expected output:

```text
[{'action': 'move', 'target': (3, 2)}, {'action': 'pick'}, {'action': 'move', 'target': (6, 4)}, {'action': 'place'}]
True
{'gripper_open': True, 'name': 'Robot_01', 'position': (6, 4), 'carrying': False}
(6, 4)
```

### Scope and limitations

The current planner uses a fixed action sequence with dynamically assigned positions. It does not yet perform autonomous search, collision-aware motion planning, or mathematical optimization. Movement is modeled as a discrete state update rather than physical robot dynamics. Execution stops on a failed or unknown action, but previously completed actions are not rolled back.

## Development roadmap

The project is under active development. Planned extensions include:

- Independent state verification and automated tests
- Structured information models and data serialization
- ROS 2 communication and simulation integration
- Model Context Protocol (MCP) interfaces
- LLM-assisted planning and BDI-based agent architectures
- Mathematical optimization for constrained task and motion planning

These extensions are future development goals, not features of the current prototype.
