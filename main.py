import os
import json
from dotenv import load_dotenv

from src.state import WorkflowState
from src.agents.analyst_agent import AnalystAgent
from src.agents.faq_agent import FAQAgent
from src.agents.writer_agent import WriterAgent
from src.utils.competitor_gen import generate_competitor_data

load_dotenv()


def main():
    print("Starting Content Generation System...")
    
    # 1. Load Raw Data
    try:
        with open("data/raw_product.json", "r") as f:
            raw_data = json.load(f)
            raw_text = json.dumps(raw_data)
    except Exception as e:
        print(f"Error loading data/raw_product.json: {e}")
        return

    # Initialize State
    state = WorkflowState(raw_input_text=raw_text)

    # 2. Pipeline Execution
    
    # --- Node 1: Analyst ---
    analyst = AnalystAgent()
    state = analyst.run(state)

    # --- Node 2: Logic Block ---
    print("[Logic Block] Generating competitor data...")
    state.competitor_data = generate_competitor_data()

    # --- Node 3: FAQ Generator ---
    faq_gen = FAQAgent()
    state = faq_gen.run(state)

    # --- Node 4: Writer ---
    writer = WriterAgent()
    state = writer.run(state)

    print("\nPipeline Complete!")
    print("Check the 'output/' folder for your 3 JSON files.")


if __name__ == "__main__":
    main()
