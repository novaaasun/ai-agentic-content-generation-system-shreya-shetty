import os
import json
from openai import OpenAI
from src.state import WorkflowState
from src.models import FAQPage, ComparisonPage, ProductPage


class WriterAgent:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def run(self, state: WorkflowState) -> WorkflowState:
        print("[Writer Agent] Drafting content pages...")

        # --- Sub-task 1: Write FAQ Page ---
        print("   > Writing FAQ Page JSON...")
        faq_prompt = (
            f"Create a structured FAQ Page using these questions: {state.generated_questions}. "
            f"Answer them based on: {state.product.model_dump_json()}. "
            "Do NOT use any emojis or Unicode symbols in the content."
        )
        
        faq_completion = self.client.beta.chat.completions.parse(
            model="gpt-4o-2024-08-06",
            messages=[{"role": "user", "content": faq_prompt}],
            response_format=FAQPage,
        )
        state.final_faq_page = faq_completion.choices[0].message.parsed
        self._save_json("faq.json", state.final_faq_page.model_dump())

        # --- Sub-task 2: Write Comparison Page ---
        print("   > Writing Comparison Page JSON...")
        comp_prompt = (
            f"Compare our product ({state.product.name}) vs competitor ({state.competitor_data}). "
            "Be fair but highlight our advantages. Output structured JSON. "
            "Do NOT use any emojis or Unicode symbols in the content."
        )
        
        comp_completion = self.client.beta.chat.completions.parse(
            model="gpt-4o-2024-08-06",
            messages=[{"role": "user", "content": comp_prompt}],
            response_format=ComparisonPage,
        )
        state.final_comparison_page = comp_completion.choices[0].message.parsed
        self._save_json("comparison_page.json", state.final_comparison_page.model_dump())

        # --- Sub-task 3: Write Product Page ---
        print("   > Writing Product Page JSON...")
        prod_prompt = (
            f"Write a high-converting product landing page for: {state.product.model_dump_json()}. "
            "Do NOT use any emojis or Unicode symbols in the content."
        )
        
        prod_completion = self.client.beta.chat.completions.parse(
            model="gpt-4o-2024-08-06",
            messages=[{"role": "user", "content": prod_prompt}],
            response_format=ProductPage,
        )
        state.final_product_page = prod_completion.choices[0].message.parsed
        self._save_json("product_page.json", state.final_product_page.model_dump())

        print("[Writer Agent] All pages written and saved to /output.")
        return state

    def _save_json(self, filename: str, data: dict):
        # Ensure output directory exists
        os.makedirs("output", exist_ok=True)
        with open(f"output/{filename}", "w") as f:
            json.dump(data, f, indent=2)

