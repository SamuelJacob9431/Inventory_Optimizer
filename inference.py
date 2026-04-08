import os
from openai import OpenAI
from tasks.easy import create_env as easy_env
from tasks.medium import create_env as medium_env
from tasks.hard import create_env as hard_env
from env.models import Action

# Mandatory configuration variables
API_BASE_URL = os.getenv("API_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4-mini")
HF_TOKEN = os.getenv("HF_TOKEN", os.getenv("OPENAI_API_KEY", "dummy"))

# Initialize the OpenAI client as required by the checklist
client = OpenAI(
    base_url=API_BASE_URL,
    api_key=HF_TOKEN,
)

class OpenAIAgent:
    def act(self, state):
        prompt = f"""
        You are an inventory management AI.
        Current parameters:
        Day: {state.day}
        Inventory: {state.inventory}
        Demand: {state.demand}
        
        Output only an integer representing the order quantity to replenish stock (0-50).
        """
        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.0,
                max_tokens=10
            )
            output = response.choices[0].message.content.strip()
            qty = int(output)
        except Exception:
            # Fallback for inference stability
            qty = 20
        return Action(order_quantity=max(0, min(50, qty)))

def run_inference(task_name, env_fn):
    print(f"[START] {task_name}")
    env = env_fn()
    state = env.reset()
    agent = OpenAIAgent()
    
    done = False
    episode_reward = 0.0
    
    while not done:
        action = agent.act(state)
        print(f"[STEP] Day: {state.day} | Inventory: {state.inventory} | Demand: {state.demand} | Action: {action.order_quantity}")
        state, reward, done, _ = env.step(action)
        episode_reward += reward.value
        
    print(f"[END] Total Episode Reward: {episode_reward:.4f}")

if __name__ == "__main__":
    run_inference("Easy", easy_env)
    run_inference("Medium", medium_env)
    run_inference("Hard", hard_env)
