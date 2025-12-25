from typing import Dict, Any


def generate_competitor_data() -> Dict[str, Any]:
    """
    A logic block that generates a static 'Competitor' product for comparison.
    In a real system, this might fetch from a database.
    """
    return {
        "name": "DullSkin Generic Serum",
        "concentration": "5% Vitamin C",
        "skin_type": "Oily only",
        "key_ingredients": ["Vitamin C", "Water", "Alcohol"],
        "benefits": ["Basic hydration"],
        "how_to_use": "Apply 5 drops daily",
        "side_effects": "High chance of dryness",
        "price": "₹450"
    }

