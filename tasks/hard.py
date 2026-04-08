from env.inventory_env import InventoryEnv

def create_env():
    return InventoryEnv(
        demand_range=(5, 50),    # high uncertainty
        spoilage_rate=0.2,       # high waste
        stockout_penalty=12      # harsh penalty
    )

def grade(agent):
    from grader.evaluator import evaluate
    return evaluate(agent, create_env)