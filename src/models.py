from typing import List, Optional
from pydantic import BaseModel, Field


# --- 1. Internal Data Model (The "Clean Internal Model") ---
class ProductData(BaseModel):
    name: str
    concentration: str
    skin_type: List[str]
    key_ingredients: List[str]
    benefits: List[str]
    how_to_use: str
    side_effects: str
    price: str
    currency: str = "INR"


# --- 2. The Output Templates (The Blueprints) ---


# Template for FAQ Page
class FAQItem(BaseModel):
    category: str = Field(..., description="Category like Safety, Usage, etc.")
    question: str
    answer: str


class FAQPage(BaseModel):
    page_title: str
    meta_description: str
    faqs: List[FAQItem]


# Template for Comparison Page
class ComparisonPoint(BaseModel):
    feature: str
    our_product: str
    competitor_product: str
    winner: str = Field(..., description="Who wins this point? 'Us', 'Them', or 'Tie'")


class ComparisonPage(BaseModel):
    title: str
    competitor_name: str
    comparison_table: List[ComparisonPoint]
    summary_verdict: str


# Template for Product Page
class ProductPage(BaseModel):
    headline: str
    hero_description: str
    benefits_list: List[str]
    usage_instructions_step_by_step: List[str]
    safety_warning: Optional[str]

