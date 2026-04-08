from env.inventory_env import InventoryEnv
from env.models import Action

env = InventoryEnv()

obs = env.reset()
print("Initial Observation:", obs)

done = False

while not done:
    action = Action(order_quantity=20)
    obs, reward, done, _ = env.step(action)
    print(f"Day {obs.day} | Reward: {reward.value:.2f} | Inventory: {obs.inventory}")