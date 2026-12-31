# Robotics Systems Lab

Research-oriented experiments in robotic systems, task planning, mathematical optimization, and autonomous decision-making.

## Current prototype

A pure Python pick-and-place system in a simplified 2D grid.

- Rule-based task planning and modular action execution
- Preconditions, boundary checks, post-action verification, and failure handling
- JSON state persistence and XML robot capability descriptions
- Manual validation, including fault injection

## Structure

```text
environment.py        # Environment state
robot.py              # Robot state and actions
planner.py            # Task plan generation
executor.py           # Execution and verification
information_model.py  # JSON persistence and XML parsing
robot_model.xml       # Robot capabilities
state.json            # Stored example state
main.py               # System demonstration
```

## Usage

Run from the repository root with Python 3 (no external dependencies):

```bash
python3 main.py
```

The demo executes a pick-and-place task, reads the XML model, and compares the live robot state with a stored JSON snapshot. The snapshot is not automatically updated.

## Roadmap

- ROS 2 and MCP integration
- LLM-assisted planning and BDI agents
- Mathematical optimization and automated testing
