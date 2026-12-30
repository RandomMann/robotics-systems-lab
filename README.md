# Robotics Systems Lab

Research-oriented experiments in robotic systems, task planning, mathematical optimization, and autonomous decision-making.

## Current prototype

A pure Python pick-and-place system in a simplified 2D grid.

- Rule-based task planning with dynamic target coordinates
- Action preconditions and movement boundary checks
- Sequential execution, post-action state verification, and failure handling
- Manual validation, including fault injection

## Structure

```text
environment.py   # Environment state
robot.py         # Robot state and actions
planner.py       # Task plan generation
executor.py      # Execution and state verification
main.py          # System integration
```

## Usage

Run from the repository root with Python 3 (no external dependencies):

```bash
python3 main.py
```

The example moves an object from `(3, 2)` to `(6, 4)` and reports the execution result and final states.

The current planner uses a fixed action sequence; verification checks simulated state rather than physical sensor feedback.

## Roadmap

- Structured information models (JSON/XML)
- ROS 2 and MCP integration
- LLM-assisted planning and BDI agents
- Mathematical optimization and automated testing
