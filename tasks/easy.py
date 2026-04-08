from env.inventory_env import InventoryEnv


def create_env():
    return InventoryEnv(
        demand_range=(15, 25),
        spoilage_rate=0.05,
        stockout_penalty=5
    )


def grade(agent):
    from grader.evaluator import evaluate
    return evaluate(agent, create_env)