from typing import Dict, Any, Optional
from pydantic import BaseModel
from src.models import ProductData, FAQPage, ComparisonPage, ProductPage


class WorkflowState(BaseModel):
    """
    This object travels through the pipeline. 
    Each agent reads from it and writes back to it.
    """
    # Raw Input
    raw_input_text: str = ""
    
    # Structured Internal Data (Agent 1 Output)
    product: Optional[ProductData] = None
    
    # Generated Content (Agent 2 Output)
    generated_questions: list[str] = []
    
    # Logic Block Output
    competitor_data: Dict[str, Any] = {}
    
    # Final Outputs (Agent 3 Output)
    final_faq_page: Optional[FAQPage] = None
    final_comparison_page: Optional[ComparisonPage] = None
    final_product_page: Optional[ProductPage] = None

