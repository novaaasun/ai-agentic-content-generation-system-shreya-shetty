import json
import os
from openai import OpenAI
from src.state import WorkflowState
from src.models import ProductData


class AnalystAgent:
    def __init__(self):
        # Ensure you have OPENAI_API_KEY in your environment variables
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def run(self, state: WorkflowState) -> WorkflowState:
        print("[Analyst Agent] Parsing raw data...")

        # 1. System Prompt
        system_prompt = (
            "You are an expert Data Analyst. "
            "Your job is to extract product details from raw text and structure them strictly."
        )

        # 2. Call OpenAI with Structured Outputs (Function Calling / JSON Mode)
        # Using the latest beta parse method for Pydantic is the most robust way.
        completion = self.client.beta.chat.completions.parse(
            model="gpt-4o-2024-08-06",  # Or gpt-4o-mini
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Extract this data:\n{state.raw_input_text}"}
            ],
            response_format=ProductData,
        )

        # 3. Update State
        structured_data = completion.choices[0].message.parsed
        state.product = structured_data
        
        print(f"[Analyst Agent] Successfully parsed: {state.product.name}")
        return state

