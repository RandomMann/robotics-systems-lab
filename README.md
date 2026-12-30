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
- Post-action state verification for movement, grasping, and release
- Early termination when an action fails, is unknown, or does not produce the expected state
- State reporting after execution

### Project structure

```text
robotics-systems-lab/
├── environment.py   # Grid dimensions and object position
├── robot.py         # Robot state, actions, and precondition checks
├── planner.py       # Rule-based task plan generation
├── executor.py      # Action dispatch, state verification, and failure handling
└── main.py          # Module integration and demonstration
```

The planner reads the object position from the environment and generates an ordered list of action descriptions. The executor interprets the plan and calls the robot's action methods. Both the planner and the robot access the same environment instance.

### Execution and state verification

Each planned action is dispatched to the robot and checked in two stages:

1. Check the Boolean result returned by the action method.
2. Call `Executor.verify(step)` to compare the resulting simulated state with the expected postconditions.

| Action | State verification |
| --- | --- |
| `move` | The robot reaches the requested target. If it is carrying the object, the object must also be at the robot's position. |
| `pick` | The gripper is closed, the carrying flag is true, and the robot and object positions coincide. |
| `place` | The gripper is open, the carrying flag is false, and the robot and object positions coincide. |

Execution is aborted if either check fails. The verifier reads state without modifying it.

### Getting started

The current prototype requires Python 3 and has no third-party runtime dependencies.

```bash
git clone https://github.com/RandomMann/robotics-systems-lab.git
cd robotics-systems-lab
python3 main.py
```

The demonstration initializes an 8 × 6 grid, a robot at `(1, 1)`, and an object at `(3, 2)`. The objective is to relocate the object to `(6, 4)`.

Intended successful output:

```text
[{'action': 'move', 'target': (3, 2)}, {'action': 'pick'}, {'action': 'move', 'target': (6, 4)}, {'action': 'place'}]
True
{'gripper_open': True, 'name': 'Robot_01', 'position': (6, 4), 'carrying': False}
(6, 4)
```

### Manual validation

The prototype has been manually exercised with normal execution, out-of-bounds targets, unknown actions, and a fault-injection scenario. In the fault-injection scenario, the robot reports a successful move but its position is deliberately set to `(2, 2)` instead of `(3, 2)`. The executor detects the mismatch, returns `False`, and stops before the grasping action. The object remains at `(3, 2)`. The normal movement implementation has been restored.

**Known issue:** The current `Executor.execute()` implementation ends with a bare `return` on the successful path, so the second line of the demonstration output is currently `None` rather than the intended `True`. Changing that final statement to `return True` restores the intended Boolean interface. Failure paths still return `False`.

### Scope and limitations

The current planner uses a fixed action sequence with dynamically assigned positions. It does not yet perform autonomous search, collision-aware motion planning, or mathematical optimization. Movement is modeled as a discrete state update rather than physical robot dynamics. Execution stops on a failed or unknown action or a failed state check, but previously completed actions are not rolled back. State verification uses the simulated in-memory state, not independent sensor measurements, and does not check all possible pre-to-post state transitions.

## Development roadmap

The project is under active development. Planned extensions include:

- Correct the success-path return value and add automated regression tests
- Structured information models and data serialization
- ROS 2 communication and simulation integration
- Model Context Protocol (MCP) interfaces
- LLM-assisted planning and BDI-based agent architectures
- Mathematical optimization for constrained task and motion planning

These extensions are future development goals, not features of the current prototype.
