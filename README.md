---
title: OpenEnv Inventory
emoji: 📦
colorFrom: blue
colorTo: indigo
sdk: docker
pinned: false
---

# OpenEnv: Inventory Management

A real-world OpenEnv simulation for supply chain and inventory management. This environment requires an agent to place daily stock orders to balance stockout penalties against holding costs and spoilage, dealing with stochastic consumer demand.

## Action Space
The agent chooses how many items to order on each timestep.
- `order_quantity` (int): Number of units to order.

## Observation Space
The agent observes the current state of the inventory:
- `day` (int): The current day in the simulation.
- `inventory` (int): Current stock level.
- `demand` (int): Customer demand on the current day.

## Reward Function
Reward is calculated dynamically based on real-world economics (revenue minus ordering cost, holding cost, out-of-stock penalties, and spoilage penalties), then min-max normalized between 0.0 and 1.0.

## Reproducible Baseline
To run the reproducible heuristic baseline agent against Easy, Medium, and Hard task settings:

```bash
pip install -r requirements.txt
python -m baseline.run_baseline
```

## Running the UI
We include a Gradio App `app.py` for manual play and visualization in Hugging Face spaces:

```bash
python app.py
```
