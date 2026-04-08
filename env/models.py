from pydantic import BaseModel


class Observation(BaseModel):
    day: int
    inventory: int
    demand: int


class Action(BaseModel):
    order_quantity: int


class Reward(BaseModel):
    value: float  # must be 0.0–1.0


class State(BaseModel):
    day: int
    inventory: int
    demand: int
    last_action: int