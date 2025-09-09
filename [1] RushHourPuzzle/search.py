from node import Node
from queue import Queue, PriorityQueue
from rushHourPuzzle import RushHourPuzzle


class Search:
    """ Uninformed/Blind Search """
    @staticmethod
    def breadthFirst(initial_state):

        initial_node = Node(initial_state)
        # Check if the start element is the goal
        if initial_node.state.isGoal():
            return initial_node, 0

        # Create the OPEN FIFO queue and the CLOSED list
        open = Queue()  # A FIFO queue
        open.put(initial_node)
        closed = list()

        step = 0
        while True:
            print(f'*** Step {step} ***')
            # Check if the OPEN queue is empty => goal not found
            if open.empty():
                return None, step
            # Get the first element of the OPEN queue
            current = open.get()
            # Put the current node in the CLOSED list
            closed.append(current)
            step += 1
            # Generate the successors of the current node
            for (action, successor) in current.state.successorFunction():
                child = Node(successor, current, action)
                # Check if the child is not in the OPEN queue and the CLOSED list
                if (child.state.board not in [node.state.board for node in closed] and
                        child.state.board not in [node.state.board for node in list(open.queue)]):
                    # Check if the child is the goal
                    if child.state.isGoal():
                        print("Goal reached")
                        return child, step
                    # Put the child in the OPEN queue
                    open.put(child)

    @staticmethod
    def aStar(initial_state, heuristic=1):
        initial_node = Node(initial_state, heuristic=heuristic)
        # Create a priority queue and the CLOSED list
        open = PriorityQueue()  # a priority queue
        open.put(initial_node)
        closed = list()
        step = 0
        while True:
            print(f'*** Step {step} ***')
            # Check if the OPEN queue is empty => goal not found
            if open.empty():
                return None, step
            # Get the first element of the OPEN queue
            current = open.get()
            # Check if the current element is the goal
            if current.state.isGoal():
                return current, step
            # Put the current node in the CLOSED list
            closed.append(current)
            step += 1
            # Generate the successors of the current node
            for (action, successor) in current.state.successorFunction():
                child = Node(successor, current, action, heuristic=heuristic)
                # Check if the child is not in the OPEN queue and the CLOSED list
                if (child.state.board not in [node.state.board for node in closed] and
                        child.state.board not in [node.state.board for node in list(open.queue)]):
                    # Add the child to the open list
                    open.put(child)
                # Check if the child is already in the open queue
                elif (child.state.board in [node.state.board for node in list(open.queue)]):
                    # Search for the node in the open queue
                    for node in list(open.queue):
                        # Check if the f value for that child is smaller than the node in the open queue
                        if (node.state.board == child.state.board and node.f > child.f):
                            # If yes then replace it
                            node = child
                            break
                # Check if the child is already in the closed list
                elif (child.state.board in [node.state.board for node in closed]):
                    # Search for the node in the closed list
                    for node in closed:
                        # Check if the f value for that child is smaller than the node in the closed list
                        if (node.state.board == child.state.board and node.f > child.f):
                            # If yes then remove it from the closed list and add it to the open queue
                            closed.remove(node)
                            open.put(child)
                            break


def main():
    initial_state = RushHourPuzzle('puzzles/2-b.csv')
    RushHourPuzzle.printRushHourBoard(initial_state.board)
    goal_node, step = Search.aStar(initial_state, 2)
    if (goal_node is not None):
        print(f"Path cost: {goal_node.g}")
        print(f"Number of steps: {step}")
        print("Moves: {}".format(" ".join(map(str, goal_node.getSolution()))))
    else:
        print("No Solution Found")


if __name__ == "__main__":
    main()
