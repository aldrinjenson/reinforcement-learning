"""
Snake Gymnasium Environment for Reinforcement Learning

This is a TEMPLATE for you to implement as a learning exercise!
Follow the TODO comments to complete the implementation.

Based on the Sentdex tutorial:
https://www.youtube.com/watch?v=uKnjGn8fF70&list=PLQVvvaa0QuDf0O2DWwLZBfJeYY-JOeZB1&index=3
"""

import gymnasium as gym
import numpy as np
from gymnasium import spaces
from collections import deque
from snake.snake import SnakeGame

# Constant: Goal length for the snake (win condition)
SNAKE_LEN_GOAL = 30


class SnakeEnv(gym.Env):
    """
    Custom Snake Environment that follows the Gymnasium interface.
    
    Action Space:
        Discrete(4) - Four possible actions:
            0: Left
            1: Right
            2: Down
            3: Up
    
    Observation Space:
        Box(low=-500, high=500, shape=(35,), dtype=np.float32)
        
        The observation is a vector of 35 values:
            [0] head_x: X position of snake head (0-500)
            [1] head_y: Y position of snake head (0-500)
            [2] apple_delta_x: head_x - apple_x (relative position)
            [3] apple_delta_y: head_y - apple_y (relative position)
            [4] snake_length: Current length of the snake
            [5-34] prev_actions: Last 30 actions taken (initialized to -1)
    
    Reward Structure:
        - Death (collision): -10
        - Eating apple: score * 10
        - Default (no event): 0
    """
    
    metadata = {"render_modes": ["human"], "render_fps": 30}
    
    def __init__(self):
        """
        Initialize the Snake environment.
        
        TODO: Implement the following:
        1. Call super().__init__()
        2. Create a SnakeGame instance (self.game = SnakeGame())
        3. Define the action space using spaces.Discrete(4)
        4. Define the observation space using spaces.Box with:
           - low=-500, high=500
           - shape=(5 + SNAKE_LEN_GOAL,)  # 5 features + 30 prev actions = 35
           - dtype=np.float32
        5. Initialize self.prev_actions as a deque with maxlen=SNAKE_LEN_GOAL
        6. Initialize other tracking variables like self.done, self.score, self.reward
        """
        super().__init__()
        self.game = SnakeGame()
        
        # TODO: Initialize the game instance
        # self.game = ...
        
        # TODO: Define action space (4 discrete actions: 0=Left, 1=Right, 2=Down, 3=Up)
        # self.action_space = ...
        self.action_space = spaces.Discrete(4)
        
        # TODO: Define observation space
        # Shape is (35,) = 5 base features + 30 previous actions
        # self.observation_space = ...
        self.observation_space = spaces.Box(low=0, high=max(self.game.grid_size, 4), shape=(13,), dtype=np.float32)
        
        # TODO: Initialize deque for tracking previous actions
        self.prev_actions = deque(maxlen=SNAKE_LEN_GOAL)
        for _ in range(SNAKE_LEN_GOAL):
            self.prev_actions.append(-1)
        
        # TODO: Initialize other variables
        self.done = False
        self.reward = 0
        self.score = 0
        pass
    
    def reset(self, seed=None, options=None):
        """
        Reset the environment to initial state.
        
        Args:
            seed: Random seed for reproducibility
            options: Additional options (not used)
        
        Returns:
            observation (np.array): Initial observation
            info (dict): Additional information
        
        TODO: Implement the following:
        1. Call super().reset(seed=seed) to handle seeding
        2. Reset the game: state = self.game.reset()
        3. Reset tracking variables (self.done, self.reward, self.score)
        4. Fill prev_actions deque with -1 values (SNAKE_LEN_GOAL times)
        5. Build the initial observation:
           - head_x = state['snake_head'][0]
           - head_y = state['snake_head'][1]
           - apple_delta_x = head_x - state['apple_position'][0]
           - apple_delta_y = head_y - state['apple_position'][1]
           - snake_length = len(state['snake_position'])
           - observation = [head_x, head_y, apple_delta_x, apple_delta_y, snake_length] + list(prev_actions)
        6. Convert observation to np.array with dtype=np.float32
        7. Return observation and empty info dict
        """
        super().reset(seed=seed)
        
        # TODO: Reset the game
        # state = self.game.reset()
        
        # TODO: Reset tracking variables
        # self.done = False
        # self.reward = 0
        # self.score = 0
        
        # TODO: Initialize prev_actions with -1 values
        # self.prev_actions.clear()
        # for _ in range(SNAKE_LEN_GOAL):
        #     self.prev_actions.append(-1)
        
        # TODO: Build observation
        # Extract head position
        # head_x = ...
        # head_y = ...
        
        # Calculate apple deltas (relative position to apple)
        # apple_delta_x = ...
        # apple_delta_y = ...
        
        # Get snake length
        # snake_length = ...
        
        # Combine into observation vector
        # observation = [head_x, head_y, apple_delta_x, apple_delta_y, snake_length] + list(self.prev_actions)
        # observation = np.array(observation, dtype=np.float32)
        
        # TODO: Return observation and info
        # return observation, {}
        
        pass
    
    def step(self, action):
        """
        Execute one step in the environment.
        
        Args:
            action (int): Action to take (0=Left, 1=Right, 2=Down, 3=Up)
        
        Returns:
            observation (np.array): New observation after taking action
            reward (float): Reward for this step
            terminated (bool): Whether episode has ended
            truncated (bool): Whether episode was truncated (always False for us)
            info (dict): Additional information
        
        TODO: Implement the following:
        1. Append the action to self.prev_actions deque
        2. Take a step in the game: state = self.game.step(action)
        3. Calculate reward:
           - If state['done'] == True: reward = -10
           - Else: reward = state['score'] * 10
        4. Update self.done = state['done']
        5. Build observation (same as in reset):
           - head_x, head_y from state['snake_head']
           - apple_delta_x, apple_delta_y from head - state['apple_position']
           - snake_length from len(state['snake_position'])
           - observation = [head_x, head_y, apple_delta_x, apple_delta_y, snake_length] + list(prev_actions)
        6. Convert observation to np.array with dtype=np.float32
        7. Set terminated = self.done, truncated = False
        8. Return observation, reward, terminated, truncated, info
        """
        
        # TODO: Add action to previous actions history
        # self.prev_actions.append(action)
        
        # TODO: Execute the action in the game
        # state = self.game.step(action)
        
        # TODO: Calculate reward
        # if state['done']:
        #     self.reward = -10  # Penalty for dying
        # else:
        #     self.reward = state['score'] * 10  # Reward for eating apples
        
        # TODO: Update done flag
        # self.done = state['done']
        
        # TODO: Build observation (same structure as reset)
        # head_x = ...
        # head_y = ...
        # apple_delta_x = ...
        # apple_delta_y = ...
        # snake_length = ...
        # observation = [head_x, head_y, apple_delta_x, apple_delta_y, snake_length] + list(self.prev_actions)
        # observation = np.array(observation, dtype=np.float32)
        
        # TODO: Return the step results
        # terminated = self.done
        # truncated = False  # We don't use truncation in this environment
        # info = {}
        # return observation, self.reward, terminated, truncated, info
        
        pass
    
    def render(self):
        """
        Render the environment.
        
        TODO: Simply call self.game.render()
        """
        # TODO: Call game's render method
        # self.game.render()
        pass
    
    def close(self):
        """
        Clean up the environment.
        
        TODO: Call self.game.close() to close OpenCV windows
        """
        # TODO: Close the game
        # self.game.close()
        pass


# ==============================================================================
# TIPS FOR IMPLEMENTATION:
# ==============================================================================
# 
# 1. Understanding the Observation Space:
#    - We use feature engineering instead of raw pixels (more efficient!)
#    - The snake needs to know: where am I? where is the apple? how long am I?
#    - Previous actions help the agent learn where its body is
#
# 2. Understanding the Reward Structure:
#    - Large negative reward (-10) for dying teaches "stay alive"
#    - Positive reward (score * 10) for eating apples teaches "get apples"
#    - Zero reward otherwise means the agent must learn delayed rewards
#
# 3. Common Mistakes to Avoid:
#    - Forgetting to convert observation to np.array with dtype=np.float32
#    - Not appending action to prev_actions in step()
#    - Mixing up x and y coordinates
#    - Returning wrong tuple length from step() (should be 5 items)
#
# 4. Testing Your Implementation:
#    - Use check_env.py to verify your environment follows Gymnasium specs
#    - Use double_check_env.py to watch random actions and check rewards
#    - Print observations to verify they look correct (35 values)
#
# 5. Debugging Tips:
#    - Print the observation shape to ensure it's (35,)
#    - Print rewards to ensure they match your expectations
#    - Check that prev_actions deque has exactly 30 elements
#
# ==============================================================================
