import gymnasium as gym
from stable_baselines3 import PPO, A2C

env = gym.make("LunarLander-v3", render_mode="human")

models_dir = "models/A2C"
model_path = f"{models_dir}/145000.zip"

# model = PPO.load(model_path, env=env)
model = A2C.load(model_path, env=env)

episodes = 10
for episode in range(episodes):
    observation, info = env.reset()
    done = False
    total_reward = 0
    while not done:
        env.render()
        action, _states = model.predict(observation, deterministic=True)
        observation, reward, terminated, truncated, info = env.step(action)
        done = terminated or truncated
        total_reward += reward
    print(f"Episode {episode}: Total Reward = {total_reward}")

env.close()
