import gymnasium as gym
from stable_baselines3 import A2C, PPO
import numpy as np

def evaluate_model(model, env, n_episodes=20):
    """Evaluate a model over multiple episodes"""
    rewards = []
    episode_lengths = []
    
    for episode in range(n_episodes):
        observation, info = env.reset()
        done = False
        total_reward = 0
        steps = 0
        
        while not done:
            action, _states = model.predict(observation, deterministic=True)
            observation, reward, terminated, truncated, info = env.step(action)
            total_reward += reward
            steps += 1
            done = terminated or truncated
        
        rewards.append(total_reward)
        episode_lengths.append(steps)
        print(f"Episode {episode + 1}/{n_episodes}: Reward = {total_reward:.2f}, Steps = {steps}")
    
    return rewards, episode_lengths

# Create environment (without rendering for faster evaluation)
env = gym.make('LunarLander-v3')

print("=" * 60)
print("EVALUATING A2C MODEL")
print("=" * 60)
# Load and evaluate A2C
try:
    a2c_model = A2C.load("models/A2C/145000", env=env)
    a2c_rewards, a2c_lengths = evaluate_model(a2c_model, env, n_episodes=20)
    print(f"\nA2C Results:")
    print(f"  Average Reward: {np.mean(a2c_rewards):.2f} ± {np.std(a2c_rewards):.2f}")
    print(f"  Best Reward: {np.max(a2c_rewards):.2f}")
    print(f"  Worst Reward: {np.min(a2c_rewards):.2f}")
    print(f"  Average Episode Length: {np.mean(a2c_lengths):.2f}")
    print(f"  Success Rate (>200): {sum(1 for r in a2c_rewards if r > 200) / len(a2c_rewards) * 100:.1f}%")
except Exception as e:
    print(f"Error loading A2C model: {e}")
    a2c_rewards = None

print("\n" + "=" * 60)
print("EVALUATING PPO MODEL")
print("=" * 60)
# Load and evaluate PPO
try:
    ppo_model = PPO.load("models/PPO/145000", env=env)
    ppo_rewards, ppo_lengths = evaluate_model(ppo_model, env, n_episodes=20)
    print(f"\nPPO Results:")
    print(f"  Average Reward: {np.mean(ppo_rewards):.2f} ± {np.std(ppo_rewards):.2f}")
    print(f"  Best Reward: {np.max(ppo_rewards):.2f}")
    print(f"  Worst Reward: {np.min(ppo_rewards):.2f}")
    print(f"  Average Episode Length: {np.mean(ppo_lengths):.2f}")
    print(f"  Success Rate (>200): {sum(1 for r in ppo_rewards if r > 200) / len(ppo_rewards) * 100:.1f}%")
except Exception as e:
    print(f"Error loading PPO model: {e}")
    ppo_rewards = None

# Compare models
if a2c_rewards and ppo_rewards:
    print("\n" + "=" * 60)
    print("COMPARISON")
    print("=" * 60)
    a2c_avg = np.mean(a2c_rewards)
    ppo_avg = np.mean(ppo_rewards)
    
    if a2c_avg > ppo_avg:
        print(f"🏆 A2C wins by {a2c_avg - ppo_avg:.2f} points!")
    else:
        print(f"🏆 PPO wins by {ppo_avg - a2c_avg:.2f} points!")
    
    print(f"\nDifference: {abs(a2c_avg - ppo_avg):.2f} reward points")

env.close()

