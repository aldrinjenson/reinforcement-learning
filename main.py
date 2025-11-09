import gymnasium as gym

env = gym.make('LunarLander-v3', render_mode="human")
env.reset()

print("sample action = ", env.action_space.sample())
print("Observation space shape = ", env.observation_space.shape)
print("Sample observation = ", env.observation_space.sample())




for step in range(100):
    env.render()
    env.step(env.action_space.sample())


env.close()