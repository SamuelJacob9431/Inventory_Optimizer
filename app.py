import gradio as gr
from fastapi import FastAPI
from env.inventory_env import InventoryEnv
from env.models import Action

# Global environment instance for the simple demo
env = InventoryEnv()
obs = env.reset()

app = FastAPI()

@app.post("/reset")
def reset_api():
    # Validates against the HF space ping_url/reset POST requirement
    global obs
    obs = env.reset()
    return {"status": "reset successful"}

def step_env(order_qty):
    global obs
    action = Action(order_quantity=order_qty)
    obs, reward, done, info = env.step(action)
    
    status_msg = (
        f"Day: {obs.day} | Ordered: {order_qty} | Inventory: {obs.inventory}\n"
        f"Step Reward: {reward.value:.2f}\n"
        f"Info: {info}"
    )
    
    if done:
        status_msg += "\n\n--- Simulation Ended (Max Days Reached). Auto Resetting ---"
        obs = env.reset()
        
    return status_msg, obs.model_dump_json(indent=2)

def reset_env():
    global obs
    obs = env.reset()
    return "Environment reset.", obs.model_dump_json(indent=2)

def init_env():
    return "Ready.", obs.model_dump_json(indent=2)

with gr.Blocks(title="Inventory Management OpenEnv") as demo:
    gr.Markdown("# 📦 Inventory Management - OpenEnv Simulator")
    gr.Markdown(
        "Manage real-world supply chain by placing daily stock orders. "
        "Balance holding costs vs spoilage and out-of-stock penalties."
    )
    
    with gr.Row():
        with gr.Column():
            order_slider = gr.Slider(minimum=0, maximum=100, step=1, label="Order Quantity", value=20)
            with gr.Row():
                step_btn = gr.Button("Submit Order (Step)", variant="primary")
                reset_btn = gr.Button("Reset Environment")
        
        with gr.Column():
            status_text = gr.Textbox(label="Status / Step Result", lines=5)
            obs_text = gr.Code(label="Current Observation", language="json")

    demo.load(init_env, inputs=[], outputs=[status_text, obs_text])
    step_btn.click(fn=step_env, inputs=order_slider, outputs=[status_text, obs_text])
    reset_btn.click(fn=reset_env, inputs=[], outputs=[status_text, obs_text])
    
# Mount Gradio onto the FastAPI app
app = gr.mount_gradio_app(app, demo, path="/")

