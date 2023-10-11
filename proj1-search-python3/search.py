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
    startSuccessors = problem.getSuccessors(start)

    for state in startSuccessors:
        fringe.push([state])

    while not fringe.isEmpty():

        current_path = fringe.pop()
        current_location = current_path[-1][0]

        successors = problem.getSuccessors(current_location)

        for successor in successors:
             # Check for goal state
             if problem.isGoalState(successor[0]):
                current_path.append(successor)
                # use the directions class to return the appropriate format for directions
                return [state[1] for state in current_path]
             
            # Only add states if their location has not been visited in the path       
             elif successor[0] not in [state[0] for state in current_path]:
                 # Copy current path and push it to the fringe
                 new_path = current_path.copy()
                 new_path.append(successor)
                 fringe.push(new_path)
    
    return []


def breadthFirstSearch(problem):
    """Search the shallowest nodes in the search tree first."""

    fringe = util.Queue()

    # Get first state
    start = problem.getStartState()
    startSuccessors = problem.getSuccessors(start)

    for state in startSuccessors:
        fringe.push([state])

    while not fringe.isEmpty():

        current_path = fringe.pop()
        current_location = current_path[-1][0]

        successors = problem.getSuccessors(current_location)

        for successor in successors:
             # Check for goal state
             if problem.isGoalState(successor[0]):
                current_path.append(successor)
                return [state[1] for state in current_path]
             
            # Only add states if their location has not been visited in the path       
             elif successor[0] not in [state[0] for state in current_path]:
                 # Copy current path and push it to the fringe
                 new_path = current_path.copy()
                 new_path.append(successor)
                 fringe.push(new_path)
    
    return []
    

def uniformCostSearch(problem):
    """Search the node of least total cost first."""

    fringe = util.PriorityQueue()

    # Get first state
    start = problem.getStartState()
    startSuccessors = problem.getSuccessors(start)

    for state in startSuccessors:
        fringe.push([state], state[2])

    while not fringe.isEmpty():

        current_path = fringe.pop()
        current_location = current_path[-1][0]
        current_cost = current_path[-1][2]

        successors = problem.getSuccessors(current_location)

        for successor in successors:
            # Add the cost of the current path to the successor's cost
            # Note: have to do this tuple to list to tuple conversion because tuples are immutable
            tmp = list(successor)
            tmp[2] += current_cost
            successor = tuple(tmp)
            
             # Check for goal state
            if problem.isGoalState(successor[0]):
                current_path.append(successor)
                return [state[1] for state in current_path]
             
            # Only add states if their location has not been visited in the path       
            elif successor[0] not in [state[0] for state in current_path]:
                 # Copy current path and push it to the fringe
                 new_path = current_path.copy()
                 new_path.append(successor)
                 fringe.push(new_path, successor[2])

    return []

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""

    def addGreedyCost(state):
        """
        Hepler function to add the value of a greedy cost to a state.
        Note: have to do this tuple to list to tuple conversion because tuples are immutable
        """
        tmp = list(state)
        greedy_cost = heuristic(state[0], problem)
        ucs_cost = tmp[2]
        tmp[2]= [ucs_cost, greedy_cost]
        state = tuple(tmp)
        return state

    
    fringe = util.PriorityQueue()

    # Get first state
    start = problem.getStartState()
    startSuccessors = problem.getSuccessors(start)

    for state in startSuccessors:
        # Add the greedy cost of the node to its action cost
        print(state)
        state = addGreedyCost(state)
        print(state)
        fringe.push([state], sum(state[2]))

    while not fringe.isEmpty():

        current_path = fringe.pop()
        current_location = current_path[-1][0]
        ucs_cost = current_path[-1][2][0]

        # Check for goal state on dequeue/pop
        if problem.isGoalState(current_location):
            print(current_path)
            return [state[1] for state in current_path]
            
        successors = problem.getSuccessors(current_location)

        for successor in successors:
            # Add the cost of the current path to the successor's cost
            # Note: have to do this tuple to list to tuple conversion because tuples are immutable
            tmp = list(successor)
            tmp[2] += ucs_cost
            successor = tuple(tmp)

            # Add the greedy cost of to the successor's state
            successor = addGreedyCost(successor)
            
            # Only add states if their location has not been visited in the path       
            if successor[0] not in [state[0] for state in current_path]:
                # Copy current path and push it to the fringe
                new_path = current_path.copy()
                new_path.append(successor)

                # Priority value is Greedy g(n)+ UCS h(n) = f(n)
                fringe.push(new_path, sum(successor[2]))

    return []

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
