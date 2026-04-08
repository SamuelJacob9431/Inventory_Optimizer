import os
import OpenAI
from env.models import Action


client = OpenAI(api_key=os.getenv("OPENAPIKEY"))


class OpenAIAgent:
    def act(self, state):
        prompt = f"""
        You are managing inventory.

        Current state:
        Day: {state.day}
        Inventory: {state.inventory}
        Demand: {state.demand}

        Decide order quantity (0–50).
        Only output a number.
        """

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )

        output = response.output_text.strip()

        try:
            qty = int(output)
        except:
            qty = 20

        return Action(order_quantity=max(0, min(50, qty)))
