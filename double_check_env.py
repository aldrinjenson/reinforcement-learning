"""
Double Check Snake Environment with Random Agent

This script runs your SnakeEnv with random actions to verify:
1. Observations look correct
2. Rewards match expectations
3. Episodes end properly
4. No runtime errors occur

This is a sanity check before training your RL agent!
"""

import numpy as np
from snake.snake_env import SnakeEnv

def double_check_env(num_episodes=50, render=False):
    """
    Run multiple episodes with random actions to verify environment behavior.
    
    Args:
        num_episodes: Number of episodes to run
        render: Whether to render the game (slower but helpful for debugging)
    """
    env = SnakeEnv()
    
    episode_rewards = []
    episode_lengths = []
    
    print(f"Running {num_episodes} episodes with random actions...")
    print("=" * 60)
    
    for episode in range(num_episodes):
        obs, info = env.reset()
        done = False
        total_reward = 0
        steps = 0
        
        # Verify observation shape
        if episode == 0:
            print(f"Observation shape: {obs.shape}")
            print(f"Observation dtype: {obs.dtype}")
            print(f"Sample observation (first 10 values): {obs[:10]}")
            print("=" * 60)
        
        while not done:
            # Take random action
            action = env.action_space.sample()
            obs, reward, terminated, truncated, info = env.step(action)
            
            total_reward += reward
            steps += 1
            done = terminated or truncated
            
            if render:
                env.render()
        
        episode_rewards.append(total_reward)
        episode_lengths.append(steps)
        
        # Print progress every 10 episodes
        if (episode + 1) % 10 == 0:
            avg_reward = np.mean(episode_rewards[-10:])
            avg_length = np.mean(episode_lengths[-10:])
            print(f"Episodes {episode-8}-{episode+1}: "
                  f"Avg Reward = {avg_reward:.2f}, Avg Length = {avg_length:.1f}")
    
    env.close()
    
    # Summary statistics
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total Episodes: {num_episodes}")
    print(f"Average Reward: {np.mean(episode_rewards):.2f} ± {np.std(episode_rewards):.2f}")
    print(f"Average Episode Length: {np.mean(episode_lengths):.1f} ± {np.std(episode_lengths):.1f}")
    print(f"Min/Max Reward: {np.min(episode_rewards):.2f} / {np.max(episode_rewards):.2f}")
    print(f"Min/Max Length: {np.min(episode_lengths)} / {np.max(episode_lengths)}")
    
    # Analyze reward distribution
    negative_rewards = sum(1 for r in episode_rewards if r < 0)
    zero_rewards = sum(1 for r in episode_rewards if r == 0)
    positive_rewards = sum(1 for r in episode_rewards if r > 0)
    
    print("\nReward Distribution:")
    print(f"  Negative rewards (died without eating): {negative_rewards}")
    print(f"  Zero rewards (shouldn't happen): {zero_rewards}")
    print(f"  Positive rewards (ate at least one apple): {positive_rewards}")
    
    print("=" * 60)
    print("\nWhat to expect:")
    print("- Random agent should mostly get negative rewards (dies quickly)")
    print("- Episode length typically 10-50 steps for random actions")
    print("- Occasional positive rewards when randomly eating apples")
    print("\nIf numbers look reasonable, you're ready to train an RL agent!")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Double check Snake environment")
    parser.add_argument("--episodes", type=int, default=50, 
                       help="Number of episodes to run (default: 50)")
    parser.add_argument("--render", action="store_true",
                       help="Render the game (slower)")
    
    args = parser.parse_args()
    
    try:
        double_check_env(num_episodes=args.episodes, render=args.render)
    except Exception as e:
        print("\n" + "=" * 60)
        print("ERROR: Something went wrong!")
        print("=" * 60)
        print(f"{type(e).__name__}: {e}")
        print("\nMake sure you've fully implemented snake_env.py!")
        print("Check that all TODO sections are completed.")

