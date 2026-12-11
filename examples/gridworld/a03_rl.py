import random

from gridworld.cell_type import CellType
from gridworld.cell_type import Position
from gridworld.env import GridWorldEnv
from gridworld.grid_map import GridMap


def main():
    # 1. Setup the World (Your existing code)
    grid = GridMap(rows=5, cols=5)
    grid.set_start(Position(0, 0))
    grid.add_end(Position(4, 4))
    grid.set_cell(Position(2, 2), CellType.OBSTACLE)
    grid.print_map()

    # 2. Setup the Environment (The new RL wrapper)
    env = GridWorldEnv(grid, step_penalty=-1.0, goal_reward=10.0)

    # 3. Setup the Agent's Brain (The Q-Table / Values & Policy)
    # Q-table maps State (Position) -> Action Values [UP, DOWN, LEFT, RIGHT]
    q_table = {}

    # Hyperparameters
    episodes = 1000
    learning_rate = 0.1
    discount_factor = 0.95  # How much we care about future rewards
    epsilon = 0.1  # 10% chance to explore randomly

    # 4. The RL Training Loop
    for episode in range(episodes):
        state = env.reset()
        done = False

        while not done:
            # --- POLICY (Epsilon-Greedy) ---
            if random.uniform(0, 1) < epsilon:
                action = random.choice([0, 1, 2, 3])  # Explore
            else:
                # Exploit: Pick the action with the highest Value
                if state not in q_table:
                    q_table[state] = [0.0, 0.0, 0.0, 0.0]
                action = q_table[state].index(max(q_table[state]))

            # --- INTERACT WITH ENVIRONMENT ---
            next_state, reward, done = env.step(action)

            # --- UPDATE VALUES (Q-Learning Formula) ---
            if state not in q_table:
                q_table[state] = [0.0, 0.0, 0.0, 0.0]
            if next_state not in q_table:
                q_table[next_state] = [0.0, 0.0, 0.0, 0.0]

            old_value = q_table[state][action]
            next_max = max(q_table[next_state])

            # The magic formula that updates the "Value" of this state-action pair
            new_value = old_value + learning_rate * (reward + discount_factor * next_max - old_value)
            q_table[state][action] = new_value

            state = next_state

    print("Training complete!")

    # 5. Watch the learned Policy in action
    print("\n--- Testing Learned Policy ---")
    state = env.reset()
    done = False
    path = [state]

    while not done:
        # Pure Exploitation (No random exploration)
        action = q_table[state].index(max(q_table[state]))
        state, _, done = env.step(action)
        path.append(state)

    print("Agent found the goal! Path taken:")
    for p in path:
        print(p)


if __name__ == "__main__":
    main()
