import random
from env.models import State, Action, Observation, Reward


class InventoryEnv:
    def __init__(
        self,
        max_days=30,
        max_inventory=1000,
        demand_range=(10, 40),
        spoilage_rate=0.1,
        stockout_penalty=8,
    ):
        self.max_days = max_days
        self.max_inventory = max_inventory
        self.demand_range = demand_range
        self.spoilage_rate = spoilage_rate
        self.stockout_penalty_value = stockout_penalty

        self.current_day = 0
        self.inventory = 0

    def reset(self):
        self.current_day = 0
        self.inventory = 50

        demand = self._generate_demand()

        self.state = State(
            day=0,
            inventory=self.inventory,
            demand=demand,
            last_action=0
        )

        # ✅ Return Observation (NOT State)
        return Observation(
            day=0,
            inventory=self.inventory,
            demand=demand
        )

    def step(self, action: Action):
        order_qty = action.order_quantity

        # Add ordered stock
        self.inventory += order_qty
        self.inventory = min(self.inventory, self.max_inventory)

        # Generate demand
        demand = self._generate_demand()

        # Sales
        sales = min(self.inventory, demand)
        unmet_demand = max(0, demand - self.inventory)

        self.inventory -= sales

        # Spoilage
        spoiled = int(self.spoilage_rate * self.inventory)
        self.inventory -= spoiled

        # --- Economics ---
        selling_price = 10
        cost_price = 4
        holding_cost_per_unit = 1
        waste_penalty_per_unit = 5

        revenue = sales * selling_price
        ordering_cost = order_qty * cost_price
        holding_cost = self.inventory * holding_cost_per_unit
        stockout_penalty = unmet_demand * self.stockout_penalty_value
        waste_penalty = spoiled * waste_penalty_per_unit

        raw_reward = (
            revenue
            - ordering_cost
            - holding_cost
            - stockout_penalty
            - waste_penalty
        )

        normalized_reward = self._normalize_reward(raw_reward)

        # Next step
        self.current_day += 1
        done = self.current_day >= self.max_days

        self.state = State(
            day=self.current_day,
            inventory=self.inventory,
            demand=demand,
            last_action=order_qty
        )

        # ✅ Return Observation + Reward MODEL
        observation = Observation(
            day=self.current_day,
            inventory=self.inventory,
            demand=demand
        )

        reward = Reward(value=normalized_reward)

        info = {
            "revenue": revenue,
            "stockout": unmet_demand,
            "waste": spoiled
        }

        return observation, reward, done, info

    def _normalize_reward(self, reward):
        min_reward = -500
        max_reward = 500

        normalized = (reward - min_reward) / (max_reward - min_reward)
        return max(0.0, min(1.0, normalized))

    def state(self):
        return self.state

    def _generate_demand(self):
        return random.randint(*self.demand_range)