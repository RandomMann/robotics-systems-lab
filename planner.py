from environment import Environment


class Planner:
    def __init__(self, env: Environment):
        self.env = env

    def create_plan(self, target):
        
        object_position = self.env.object_position

        plan = [
            {"action": "move", "target": object_position},
            {"action": "pick"},
            {"action": "move", "target": target},
            {"action": "place"}
        ]
        return plan

