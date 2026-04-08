from env.inventory_env import InventoryEnv

def create_env():
    return InventoryEnv(
        demand_range=(10, 40),   # moderate randomness
        spoilage_rate=0.1,
        stockout_penalty=8
    )

def grade(agent):
    from grader.evaluator import evaluate
    return evaluate(agent, create_env)