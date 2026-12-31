import json
import xml.etree.ElementTree as ET
from pathlib import Path


def save_state(state: dict, filename: str):

    path = Path(filename)
    json_data = json.dumps(state)
    path.write_text(json_data)


def load_state(filename: str) -> dict:

    path = Path(filename)
    dict_data = json.loads(path.read_text())
    dict_data["position"] = tuple(dict_data["position"])
    
    return dict_data


def load_robot_model(filename: str) -> dict:

    # Parse the XML file and retrieve the root element
    tree = ET.parse(filename)
    root = tree.getroot()

    # Find all action elements
    action_list = []
    actions = root.findall("action")

    # Extract information from each action
    for action in actions:

        action_data = {}
        action_data["name"] = action.find("name").text
        action_data["parameter"] = action.find("parameter").text 
        action_data["description"] = action.find("description").text

        action_list.append(action_data)

    # Construct the complete robot information model
    robot_model = {
        "name": root.attrib["name"],
        "actions": action_list
    }

    return robot_model