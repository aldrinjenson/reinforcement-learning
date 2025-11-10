"""
Train Snake RL Agent - Template

Use this script AFTER implementing snake_env.py and passing check_env.py

This follows the Sentdex tutorial approach for training the Snake agent.
"""

import os
import time
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback
from snake.snake_env import SnakeEnv


class TrainingCallback(BaseCallback):
    """
    Custom callback for logging training progress.
    """
    def __init__(self, check_freq: int, save_path: str, verbose=1):
        super().__init__(verbose)
        self.check_freq = check_freq
        self.save_path = save_path
        
    def _on_step(self) -> bool:
        if self.n_calls % self.check_freq == 0:
            model_path = os.path.join(self.save_path, f"{self.n_calls}.zip")
            self.model.save(model_path)
            if self.verbose:
                print(f"Saved model at step {self.n_calls}")
        return True


def train_snake_agent():
    """
    Train a PPO agent to play Snake.
    """
    # Create directories for saving models and logs
    models_dir = "models/Snake"
    log_dir = "logs/Snake"
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(log_dir, exist_ok=True)
    
    print("=" * 60)
    print("SNAKE RL TRAINING")
    print("=" * 60)
    
    # Create environment
    print("\nCreating environment...")
    env = SnakeEnv()
    print("Action space:")
    print(env.action_space)
    print("Observation space:")
    print(env.observation_space)
    print("Action space type:")
    print(type(env.action_space))
    print("Observation space type:")
    print(type(env.observation_space))
    
    
    # # Create PPO model
    # print("Creating PPO model...")
    # model = PPO(
    #     "MlpPolicy",
    #     env,
    #     verbose=1,
    #     tensorboard_log=log_dir,
    #     learning_rate=0.0003,
    #     n_steps=2048,
    #     batch_size=64,
    # )
    
    # print(f"\nModel will be saved to: {models_dir}")
    # print(f"Logs will be saved to: {log_dir}")
    # print("\nTo view training progress, run:")
    # print(f"  tensorboard --logdir={log_dir}")
    # print("=" * 60)
    
    # # Training configuration
    # TIMESTEPS_PER_SAVE = 5000
    # total_timesteps = 0
    
    # # Callback for saving models
    # callback = TrainingCallback(
    #     check_freq=TIMESTEPS_PER_SAVE,
    #     save_path=models_dir
    # )
    
    # try:
    #     # Train continuously (you can stop with Ctrl+C)
    #     print("\nStarting training... (Press Ctrl+C to stop)")
    #     print("=" * 60)
        
    #     while True:
    #         start_time = time.time()
            
    #         model.learn(
    #             total_timesteps=TIMESTEPS_PER_SAVE,
    #             reset_num_timesteps=False,
    #             callback=callback,
    #             tb_log_name="PPO"
    #         )
            
    #         total_timesteps += TIMESTEPS_PER_SAVE
    #         elapsed = time.time() - start_time
            
    #         print(f"\nCompleted {total_timesteps} timesteps (took {elapsed:.1f}s)")
    #         print("=" * 60)
            
    # except KeyboardInterrupt:
    #     print("\n\nTraining interrupted by user!")
    #     print(f"Total timesteps trained: {total_timesteps}")
        
    #     # Save final model
    #     final_path = os.path.join(models_dir, f"final_{total_timesteps}.zip")
    #     model.save(final_path)
    #     print(f"Final model saved to: {final_path}")
    
    # finally:
    #     env.close()
    #     print("\nTraining session ended.")


# def test_trained_agent(model_path: str, num_episodes: int = 10, render: bool = True):
#     """
#     Test a trained agent.
    
#     Args:
#         model_path: Path to the saved model
#         num_episodes: Number of episodes to test
#         render: Whether to render the game
#     """
#     print("=" * 60)
#     print("TESTING TRAINED AGENT")
#     print("=" * 60)
    
#     env = SnakeEnv()
#     model = PPO.load(model_path)
    
#     episode_rewards = []
#     episode_lengths = []
    
#     for episode in range(num_episodes):
#         obs, info = env.reset()
#         done = False
#         total_reward = 0
#         steps = 0
        
#         while not done:
#             action, _ = model.predict(obs, deterministic=True)
#             obs, reward, terminated, truncated, info = env.step(action)
#             total_reward += reward
#             steps += 1
#             done = terminated or truncated
            
#             if render:
#                 env.render()
        
#         episode_rewards.append(total_reward)
#         episode_lengths.append(steps)
#         print(f"Episode {episode + 1}: Reward = {total_reward}, Length = {steps}")
    
#     env.close()
    
#     print("=" * 60)
#     print(f"Average Reward: {sum(episode_rewards) / len(episode_rewards):.2f}")
#     print(f"Average Length: {sum(episode_lengths) / len(episode_lengths):.1f}")
#     print("=" * 60)


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Train or test Snake RL agent")
    parser.add_argument("--mode", type=str, default="train", 
                       choices=["train", "test"],
                       help="Mode: train or test")
    parser.add_argument("--model", type=str, default=None,
                       help="Path to model for testing")
    parser.add_argument("--episodes", type=int, default=10,
                       help="Number of episodes for testing")
    
    args = parser.parse_args()
    
    if args.mode == "train":
        train_snake_agent()
    # elif args.mode == "test":
    #     if args.model is None:
    #         print("Error: --model path required for testing")
    #     else:
    #         test_trained_agent(args.model, args.episodes)

