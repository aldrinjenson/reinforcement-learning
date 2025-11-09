import os
import gymnasium as gym
from time import sleep
from stable_baselines3 import PPO
import time
from utils import get_est_time_str

env = gym.make('LunarLander-v3', render_mode="human")
models_dir = "models/PPO"
logdir = "logs"
TIMESTEPS = 5000

if not os.path.exists(models_dir):
    os.makedirs(models_dir)
if not os.path.exists(logdir):
    os.makedirs(logdir)

train_start_time = time.time()    
model = PPO("MlpPolicy", env, verbose=1, tensorboard_log=logdir)

for i in range(30):
    model.learn(total_timesteps=TIMESTEPS, reset_num_timesteps=False, tb_log_name=f"PPO")
    model.save(f"{models_dir}/{TIMESTEPS*i}")
print("Model trained at time", get_est_time_str())
print("Time taken to train model: {:.2f} seconds\n".format(time.time() - train_start_time))

# episodes = 10

# for episode in range(episodes):
#     observation, info = env.reset()
#     done = False
#     total_reward = 0
#     while not done: 
#         env.render()
#         action_to_take, _states = model.predict(observation, deterministic=True)
#         print(f"\rA: {action_to_take}", end="", flush=True)
#         observation, reward, terminated, truncated, info = env.step(action_to_take)
#         total_reward += reward
#         done = terminated or truncated
#     print(f"\nEpisode {episode}: Total Reward = {total_reward}")

env.close()