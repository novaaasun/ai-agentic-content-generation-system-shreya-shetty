import os
from openai import OpenAI
from pydantic import BaseModel
from src.state import WorkflowState


# We define a tiny internal model just for the list of strings
class QuestionList(BaseModel):
    questions: list[str]


class FAQAgent:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def run(self, state: WorkflowState) -> WorkflowState:
        print("[FAQ Agent] Generating user questions...")

        if not state.product:
            print("Error: No product data found in state.")
            return state

        # 1. Create a focused prompt based on the specific product details
        system_prompt = (
            "You are a User Researcher. "
            "Generate exactly 15 distinct questions potential customers would ask about this product. "
            "Cover these categories: Safety, Usage, Purchase, Comparison, Informational. "
            "Return ONLY the questions."
        )

        user_content = (
            f"Product: {state.product.name}\n"
            f"Ingredients: {', '.join(state.product.key_ingredients)}\n"
            f"Side Effects: {state.product.side_effects}\n"
            f"Usage: {state.product.how_to_use}"
        )

        # 2. Call OpenAI
        completion = self.client.beta.chat.completions.parse(
            model="gpt-4o-2024-08-06",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            response_format=QuestionList,
        )

        # 3. Save to state
        questions = completion.choices[0].message.parsed.questions
        state.generated_questions = questions
        
        print(f"[FAQ Agent] Generated {len(questions)} questions.")
        return state

