from gridworld.cell_type import Position
from gridworld.grid_map import GridMap


class GridWorldEnv:
    """
    The RL Environment. It wraps the GridMap and handles the rules of the game.
    """
    # Define the 4 possible actions and their coordinate deltas
    ACTIONS = {
        0: Position(-1, 0),  # UP (row decreases)
        1: Position(1, 0),  # DOWN (row increases)
        2: Position(0, -1),  # LEFT (col decreases)
        3: Position(0, 1),  # RIGHT (col increases)
    }

    def __init__(self, grid_map: GridMap, step_penalty: float = -1.0, goal_reward: float = 10.0):
        self.grid_map = grid_map
        self.step_penalty = step_penalty  # Encourages finding the shortest path
        self.goal_reward = goal_reward  # Big reward for reaching the end
        self.agent_pos: Position | None = None

    def reset(self) -> Position:
        """
        Start a new episode. Place the agent at the Start position.
        Returns the initial State.
        """
        if self.grid_map.start is None:
            raise ValueError("GridMap must have a start position to reset.")
        self.agent_pos = self.grid_map.start
        return self.agent_pos

    def step(self, action: int) -> tuple[Position, float, bool]:
        """
        The agent takes an action. The environment calculates the result.

        Returns:
            next_state (Position): Where the agent ended up.
            reward (float): The points earned/lost.
            done (bool): True if the episode is over (reached an End).
        """
        if self.agent_pos is None:
            raise RuntimeError("Call reset() before step().")

        # 1. Calculate the desired next position based on the action
        delta = self.ACTIONS[action]
        next_pos = Position(self.agent_pos.row + delta.row, self.agent_pos.col + delta.col)

        # 2. Check if the move is valid using your existing GridMap logic!
        if self.grid_map.is_walkable(next_pos):
            self.agent_pos = next_pos
        # If it's an obstacle or out of bounds, the agent "bounces" and stays in place

        # 3. Calculate Reward and Done status
        done = False
        reward = self.step_penalty  # Default: lose 1 point for taking a step

        if self.agent_pos in self.grid_map.ends:
            reward = self.goal_reward
            done = True

        return self.agent_pos, reward, done
