# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).

"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
        actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]


def depthFirstSearch(problem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """

    fringe = util.Stack()

    # Get first state
    start = problem.getStartState()
    visisted = set(start)
    startSuccessors = problem.getSuccessors(start)

    # add successors to fringe
    for state in startSuccessors:
        fringe.push([state])

    while not fringe.isEmpty():
        current_path = fringe.pop()
        current_location = current_path[-1][0]
        # Have to add visited after dequeue (check autograder!)
        visisted.add(current_location)

        successors = problem.getSuccessors(current_location)

        for successor in successors:
             successor_location = successor[0]
             # Check for goal state
             if problem.isGoalState(successor_location):
                current_path.append(successor)
                # state[1] is the direction of the path. 
                return [state[1] for state in current_path]
             
            # Only add states if their location has not been visited in the path       
             elif successor_location not in visisted:
                 # Copy current path and push it to the fringe
                 updated_path = current_path.copy()
                 updated_path.append(successor)
                 fringe.push(updated_path)
    
    return []


def breadthFirstSearch(problem):
    """
        Search the shallowest nodes in the search tree first.
        ----
        Fringe: The fringe is a queue and contains search tree data.
                Each data point in the queue is formated as follows:
                1. Path (represented as a sequence of actions).
                2. State (defined by the search agent).
        Visited (set): The visited set contains states that have been
                expanded. This prevents BFS from getting caught in an
                non-terminating loop.
        State (tuple): Defined by the search agent and encodes data
                needed to achieve the goal.
        Path (list): A sequence of actions used to guide Pacman to the
                goal-state(s).
        Sucesssor (tuple): The nodes reachable by the current state.
                Formated as (state, action, stepCost)
    """
    # Grab Initial States
    start_state = problem.getStartState()
    start_successors = problem.getSuccessors(start_state)

    # Our Data Structures
    fringe = util.Queue()
    visited = set(start_state)
    
    # Load Initial States into Data Structures
    for data in start_successors:
        state = data[0]
        path = [data[1]]
        fringe.push([path, state])
        visited.add(state)
    
    while not fringe.isEmpty():
        data = fringe.pop()
        path = data[0]
        state = data[1]
        
        # This section might seem convoluted, and it is! This BFS is supposed
        # to be abstract in order to allow other search agents to redefine it.
        # However, since the state is an immutable tuple that cannot be changed
        # by a pass by reference, I have given the isGoalState() the possibility
        # of returning a new state to update the current state.
        # TLDR: isGoalState() can return True, False, or a new (updated) state.
        result = problem.isGoalState(state)
        if result == True:
            # Wooohooo! Solution was found!
            return [direction for direction in path]
        elif result != False:
            # This is helpful when there's multiple goals!
            state = result
        
        successors = problem.getSuccessors(state)
        for successor_data in successors:
            successor_state = successor_data[0]
            successor_action = successor_data[1]
            if successor_state not in visited:
                visited.add(successor_state)
                updated_path = path.copy()
                updated_path.append(successor_action)
                fringe.push([updated_path, successor_state]) 
    return []

def uniformCostSearch(problem):
    """Search the node of least total cost first."""
    fringe = util.PriorityQueue()

    # Get first state
    start = problem.getStartState()
    visited = set(start)
    startSuccessors = problem.getSuccessors(start)

    for state in startSuccessors:
        fringe.update([state], state[2])
        visited.add(state[0])

    while not fringe.isEmpty():
        current_path = fringe.pop()
        current_location = current_path[-1][0]
        current_cost = current_path[-1][2]

        # Check for goal state on dequeue/pop
        if problem.isGoalState(current_location):
            return [state[1] for state in current_path]

        successors = problem.getSuccessors(current_location)

        for successor in successors:
            # Add the cost of the current path to the successor's cost
            # Note: have to do this tuple to list to tuple conversion because tuples are immutable
            tmp = list(successor)
            tmp[2] += current_cost
            successor = tuple(tmp)

            # Only add states if their location has not been visited in the path
            successor_location = successor[0]
            # this is the cost to take the successor path
            successor_ucs_cost = successor[2]
          
            # create a new (updated) path with the successor
            updated_path = current_path.copy()
            updated_path.append(successor)

            if successor_location not in visited:
                 visited.add(successor_location)
                 # Only push the new paths if the successor hasn't been visited yet
                 fringe.update(updated_path, successor_ucs_cost)
            # do not add the goal state to the visited. We want multple paths to visit it!
            elif problem.isGoalState(successor_location):
                fringe.update(updated_path, successor_ucs_cost)
    return []

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem, heuristic=nullHeuristic):
    """
        Search the node that has the lowest combined cost and heuristic first.
        ----
        Fringe (Priority Queue): contains the following data:
            1. Path (sequnce of actions and their cumulative/ucs cost)
            2. State (defined by the search agent).        
        Visited (set): Contains states (except the goal states) that have been
            expanded / visited. This prevents the search algorithm from getting
            caught in a non-terminating loop.
        State (tuple): Defined by the search agent and encodes data needed to
            achieve the goal.
        Path (list): A sequence of actions and their cumulative/ucs costs used to 
            guide Pacman and the search algorithm to the goal-states.
        Sucesssor (tuple): The nodes reachable by the current state. The successor
            is formated as <tuple>: (state, action, step_cost).
    """
    # Grab Initial States
    start_state = problem.getStartState()
    start_successors = problem.getSuccessors(start_state)

    # Our Data Structures
    fringe = util.PriorityQueue()
    visited = set(start_state)

    # Load Initial States into Data Structures
    for data in start_successors:
        state = data[0]
        action = data[1]
        step_cost = data[2]
        path = [[action, step_cost]] # Initializes the path
        greedy_cost = heuristic(state, problem)
        total_cost = greedy_cost + step_cost
        fringe.update([path, state], total_cost)
        visited.add(state)

    while not fringe.isEmpty():
        data = fringe.pop()
        path = data[0]
        state = data[1]
        ucs = path[-1][1]

        # isGoalState can return True, False, or a new (updated) state.
        result = problem.isGoalState(state)
        if result == True:
            # Wooohooo! Solution was found!
            return [action[0] for action in path]
        elif result != False:
            # This is helpful when there's multiple goals!
            state = result

        successors = problem.getSuccessors(state)
        for successor_data in successors:
            # Extract successor data
            successor_state = successor_data[0]
            successor_action = successor_data[1]
            successor_step_cost = successor_data[2]
            # Calculations
            successor_ucs = successor_step_cost + ucs
            greedy_cost = heuristic(successor_state, problem)
            total_cost = greedy_cost + successor_ucs
            # Update/Extend Path
            updated_path = path.copy()
            updated_path.append([successor_action, successor_ucs])
            # Update Fringe and Visited Set
            if successor_state not in visited:
                visited.add(successor_state)
                fringe.update([updated_path, successor_state], total_cost) 
            elif problem.isGoalState(successor_state) == True:
                # Do not add the goal state to the visited. We want multple paths to visit it!
                # IMPORTANT: the isGoalState() can return values other than True and False!
                fringe.update([updated_path, successor_state], total_cost)
    return []

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch