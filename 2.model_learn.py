import gymnasium as gym
from time import sleep
from stable_baselines3 import A2C
import time

env = gym.make('LunarLander-v3', render_mode="human")

from datetime import datetime
import pytz

def get_est_time_str():
    est = pytz.timezone('US/Eastern')
    return datetime.now(est).strftime('%Y-%m-%d %I:%M:%S %p %Z')

train_start_time = time.time()    
print("Creating model at time", get_est_time_str())
model = A2C("MlpPolicy", env, verbose=1)
model.learn(total_timesteps=5000)
print("Model trained at time", get_est_time_str())
print("Time taken to train model: {:.2f} seconds\n".format(time.time() - train_start_time))

episodes = 10

for episode in range(episodes):
    observation, info = env.reset()
    done = False
    total_reward = 0
    while not done: 
        env.render()
        action_to_take, _states = model.predict(observation, deterministic=True)
        print(f"\rA: {action_to_take}", end="", flush=True)
        observation, reward, terminated, truncated, info = env.step(action_to_take)
        total_reward += reward
        done = terminated or truncated
    print(f"\nEpisode {episode}: Total Reward = {total_reward}")
        # sleep(0.5)

env.close()