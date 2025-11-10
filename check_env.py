"""
Check Snake Environment

This script uses Stable Baselines3's env_checker to verify that
your SnakeEnv implementation follows the Gymnasium interface correctly.

Run this after implementing snake_env.py to catch any issues!
"""

from stable_baselines3.common.env_checker import check_env
from snake.snake_env import SnakeEnv

if __name__ == "__main__":
    print("Creating Snake environment...")
    env = SnakeEnv()
    
    print("\nRunning environment checks...")
    print("=" * 60)
    
    try:
        check_env(env, warn=True)
        print("=" * 60)
        print("✓ Environment check passed!")
        print("\nYour implementation follows the Gymnasium interface correctly.")
        print("Next step: Run double_check_env.py to verify behavior with random actions.")
    except Exception as e:
        print("=" * 60)
        print("✗ Environment check failed!")
        print(f"\nError: {e}")
        print("\nPlease fix the issues above and run this script again.")
    finally:
        env.close()

