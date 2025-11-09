import gymnasium as gym
from time import sleep

env = gym.make('LunarLander-v3', render_mode="human")
# print("env.unwrapped = ", env.unwrapped.__doc__)
env.reset()

print("sample action = ", env.action_space.sample())
print("action space = ", env.action_space)
print("number of possible actions = ", env.action_space.n)
print("Observation space shape = ", env.observation_space.shape)
print("Sample observation = ", env.observation_space.sample())

# Action meanings for LunarLander
ACTION_MEANINGS = {
    0: "Do nothing",
    1: "Fire left engine",
    2: "Fire main engine",
    3: "Fire right engine"
}

print("\nAvailable actions:")
for action_num in range(env.action_space.n):
    print(f"  {action_num}: {ACTION_MEANINGS[action_num]}")

def main():
    for step in range(100):
        env.render()
        # action_to_take = env.action_space.sample()
        action_to_take = 1 if step % 2 == 0 else 3
        # print(f"Step {step}: Taking action {action_to_take} ({ACTION_MEANINGS[action_to_take]})")
        observation, reward, terminated, truncated, info = env.step(action_to_take)

        # print("observation = ", observation)
        print("reward = ", reward)
        # print("terminated = ", terminated)
        # print("truncated = ", truncated)
        # print("info = ", info)
        sleep(0.2)
        if terminated or truncated:
            break
    env.close()


if __name__ == "__main__":
    main()