# Snake RL Environment - Learning Exercise

This directory contains a Snake game implementation and a Gymnasium environment template for training reinforcement learning agents.

## Files Overview

### 1. `snake.py` - ✅ Complete
The Snake game implemented as an OOP class (`SnakeGame`). This is fully implemented and ready to use.

**Key Features:**
- `reset()`: Reset game to initial state
- `step(action)`: Take an action and update game state
- `render()`: Display the game using OpenCV
- Collision detection methods
- Can be played manually by running: `python snake/snake.py`

**Actions:**
- 0: Left
- 1: Right  
- 2: Down
- 3: Up

### 2. `snake_env.py` - ⚠️ YOUR TASK
This is a **template** with detailed TODO comments. You need to implement the Gymnasium environment interface.

**What to Implement:**
1. `__init__()`: Set up action/observation spaces and initialize variables
2. `reset()`: Reset environment and return initial observation
3. `step(action)`: Execute action and return (observation, reward, terminated, truncated, info)
4. `render()` and `close()`: Simple wrappers for game methods

**Observation Space:** 35 features
- [0-1]: Snake head position (x, y)
- [2-3]: Apple delta (relative position to apple)
- [4]: Snake length
- [5-34]: Last 30 actions taken

**Reward Structure:**
- Death (collision): -10
- Eating apple: score × 10
- Default: 0

## Implementation Steps

### Step 1: Implement `snake_env.py`
Open `snake/snake_env.py` and complete all the TODO sections. The file has extensive comments to guide you!

### Step 2: Test Your Implementation
After implementing the environment, test it:

```bash
# Run environment checker (from project root)
python check_env.py

# Run random agent test
python double_check_env.py

# Optional: render the game while testing
python double_check_env.py --render
```

### Step 3: Train Your RL Agent
Once your environment passes the checks, you can train an agent:

```python
from stable_baselines3 import PPO
from snake.snake_env import SnakeEnv

env = SnakeEnv()
model = PPO("MlpPolicy", env, verbose=1)
model.learn(total_timesteps=100000)
model.save("snake_ppo_model")
```

## Learning Resources

This implementation follows the Sentdex tutorial:
- [YouTube Tutorial](https://www.youtube.com/watch?v=uKnjGn8fF70&list=PLQVvvaa0QuDf0O2DWwLZBfJeYY-JOeZB1&index=3)

### Key RL Concepts You'll Learn:

1. **Observation Space**: How to design features for your agent
   - We use feature engineering instead of raw pixels
   - The agent needs to know: position, goal location, history

2. **Action Space**: Discrete actions (4 directions)

3. **Reward Shaping**: How to incentivize desired behavior
   - Negative rewards punish bad actions (death)
   - Positive rewards encourage good actions (eating apples)

4. **Episode Structure**: Understanding reset() and step() cycle

## Common Mistakes to Avoid

1. ❌ Forgetting to convert observation to `np.array` with `dtype=np.float32`
2. ❌ Not appending action to `prev_actions` in `step()`
3. ❌ Returning wrong tuple length from `step()` (should be 5 items)
4. ❌ Not initializing `prev_actions` deque with -1 values in `reset()`

## Debugging Tips

- Print observation shape to verify it's `(35,)`
- Print rewards after each step to verify they match expectations
- Use `double_check_env.py --render` to watch the snake play
- Check that `prev_actions` deque has exactly 30 elements

## Next Steps After Implementation

1. ✅ Pass `check_env.py` validation
2. ✅ Verify behavior with `double_check_env.py`
3. 🚀 Train your first RL agent with PPO
4. 📊 Monitor training with TensorBoard
5. 🎯 Experiment with different reward structures and observations

Good luck with your RL learning journey! 🐍🎮

