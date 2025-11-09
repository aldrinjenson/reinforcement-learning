# Reinforcement Learning with Gymnasium

This project demonstrates basic reinforcement learning concepts using OpenAI Gymnasium.

## Setup

1. **Create and activate the virtual environment:**

```bash
python3 -m venv venv
source venv/bin/activate
```

2. **Install dependencies:**

```bash
pip install -r requirements.txt
```

## Running the Notebook

Start Jupyter Notebook:

```bash
jupyter notebook
```

Then open `cartpole_example.ipynb` in your browser.

Alternatively, you can use JupyterLab:

```bash
jupyter lab
```

## What's Inside

- **cartpole_example.ipynb**: A beginner-friendly notebook that demonstrates:
  - Creating a Gymnasium environment (CartPole-v1)
  - Understanding observations and actions
  - Running a simple random agent
  - Tracking rewards

## CartPole Environment

The CartPole environment simulates a pole balanced on a cart. The goal is to keep the pole upright by moving the cart left or right.

- **Observation Space**: 4 values (cart position, cart velocity, pole angle, pole angular velocity)
- **Action Space**: 2 discrete actions (0 = push left, 1 = push right)
- **Reward**: +1 for each timestep the pole remains upright
- **Episode Termination**: Pole angle > ±12° or cart position > ±2.4

## Next Steps

This example uses random actions. To create a smarter agent, you can:
- Implement Q-Learning
- Use Deep Q-Networks (DQN)
- Try Policy Gradient methods
- Explore other Gymnasium environments

