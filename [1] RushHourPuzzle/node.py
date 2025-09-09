from rushHourPuzzle import RushHourPuzzle


class Node:

    def __init__(self, rushHourPuzzle, parent=None, action="", c=1, heuristic=1):
        self.state = rushHourPuzzle
        self.parent = parent
        self.action = action
        self.g = 0 if not self.parent else self.parent.g + c
        self.setF(heuristic)

    def __lt__(self, other):
        # Define the comparison based on 'f' attribute
        return self.f < other.f

    # Choose one of the available heuristics
    def setF(self, heuristic):
        heuristics = {1: self.heuristic1(),
                      2: self.heuristic2(),
                      3: self.heuristic3()}
        self.f = self.g + heuristics[heuristic]

    """ First heuristic: Distance from target vehicle to the exit """

    def heuristic1(self):
        for vehicle in self.state.vehicles:
            if vehicle["id"] == 'X':
                return self.state.board_width-2-vehicle["x"]

    """ Second heuristic: number of vehicles that block the way to the exit """

    def heuristic2(self):
        for vehicle in self.state.vehicles:
            if vehicle["id"] == 'X':
                unique_vehicles = set(
                    self.state.board[vehicle["y"]][vehicle["x"]:])
                if ' ' in unique_vehicles:
                    return self.heuristic1()+len(unique_vehicles)-2
                return self.heuristic1()+len(unique_vehicles)-1

    """ Third heuristic: number of vehicles that block the (unmovable) way to the exit"""

    def heuristic3(self):
        for vehicle in self.state.vehicles:
            if vehicle["id"] == 'X':
                unique_vehicles = [item for item in set(
                    self.state.board[vehicle["y"]][vehicle["x"] + vehicle["length"]:]) if item != " "]

                considered_unique_vehicles = []

                for v in unique_vehicles:
                    target_vehicle = [
                        element for element in self.state.vehicles if element['id'] == v][0]
                    vertical_array = []
                    for i in range(len(self.state.board)):
                        vertical_array.append(
                            self.state.board[i][target_vehicle["x"]])

                    spaces_before = 0
                    spaces_after = 0
                    for c in vertical_array[:target_vehicle["y"]][::-1]:
                        if c != " ":
                            break
                        spaces_before += 1

                    for c in vertical_array[target_vehicle["y"]+target_vehicle["length"]:]:
                        if c != " ":
                            break
                        spaces_after += 1

                    if (not (spaces_before >= target_vehicle["length"] or spaces_after >= target_vehicle["length"])):
                        considered_unique_vehicles.append(target_vehicle["id"])

#                    if (target_vehicle["length"] == 3 and (target_vehicle["y"] + spaces_after) > 2):
#                        considered_unique_vehicles.append(target_vehicle["id"])
#                    elif (target_vehicle["length"] == 2) and (((target_vehicle["y"] + spaces_after) > 2) or #((target_vehicle["y"] - spaces_before) == 0)):
#                        considered_unique_vehicles.append(target_vehicle["id"])

                return 2 * self.heuristic1() + 25 * len(considered_unique_vehicles)

    def getPath(self):
        states = []
        node = self
        while node != None:
            states.append(node.state)
            node = node.parent
        return states[::-1]

    def getSolution(self):
        actions = []
        node = self
        while node != None:
            actions.append(node.action)
            node = node.parent
        return actions[::-1]
