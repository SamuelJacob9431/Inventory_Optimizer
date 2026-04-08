import random
import numpy as np


def evaluate(agent, env_fn, episodes=50, seed=42):
    random.seed(seed)
    np.random.seed(seed)

    total_rewards = []

    for _ in range(episodes):
        env = env_fn()
        state = env.reset()
        done = False

        episode_reward = 0

        while not done:
            action = agent.act(state)
            state, reward, done, _ = env.step(action)
            episode_reward += reward.value

        total_rewards.append(episode_reward)

    avg_reward = sum(total_rewards) / len(total_rewards)

    # Normalize final score (important)
    max_possible = env.max_days  # since reward is max 1 per step
    score = avg_reward / max_possible

    return round(score, 4)