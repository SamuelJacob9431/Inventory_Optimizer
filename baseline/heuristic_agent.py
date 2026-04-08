from env.models import Action

class HeuristicAgent:
    def __init__(self, target_inventory=80):
        self.target_inventory = target_inventory

    def act(self, state):
        # Always order based on target inventory minus current inventory plus next expected demand.
        # Demand fluctuates, but let's assume we order what we expect to need 
        # plus buffer up to target_inventory.
        
        # Simple policy:
        order_qty = max(0, self.target_inventory - state.inventory + state.demand)
        
        # Cap order size if we wish, or keep it as is
        order_qty = min(50, order_qty)  # Cap arbitrarily to 50 for safety
        
        return Action(order_quantity=order_qty)
