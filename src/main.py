import os
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.data_prep import load_data, normalize_ratings, get_item_tags, get_all_tags
from src.user_model import calculate_tag_appeal, calculate_tag_weights, calculate_interaction_weights
from src.explanations import generate_explanations
from src.recommendation import get_recommendations

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    items_path = os.path.join(base_dir, 'data', 'items.csv')
    ratings_path = os.path.join(base_dir, 'data', 'ratings.csv')
    
    print("Loading data...")
    items_df, ratings_df = load_data(items_path, ratings_path)
    
    print("Normalizing ratings...")
    ratings_df = normalize_ratings(ratings_df)
    
    print("Extracting tags...")
    item_tags = get_item_tags(items_df)
    all_tags = get_all_tags(items_df)
    
    print("Calculating user model...")
    tag_appeals = calculate_tag_appeal(ratings_df, item_tags, all_tags)
    tag_weights = calculate_tag_weights(tag_appeals)
    
    # Optional: Interaction weights
    # interaction_weights = calculate_interaction_weights(ratings_df, item_tags, all_tags, tag_weights)
    
    print("\n--- User Preferences ---")
    explanations = generate_explanations(tag_weights, item_tags, items_df, ratings_df)
    for exp in explanations:
        print(f"[{exp['weight']:.2f}] {exp['statement']}")
        
    print("\n--- Recommendations ---")
    rated_item_ids = set(ratings_df['item_id'].unique())
    recommendations = get_recommendations(tag_weights, item_tags, all_tags, items_df, rated_item_ids)
    
    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec['title']} (Score: {rec['score']:.2f})")
        print(f"   Tags: {', '.join(rec['tags'])}")

if __name__ == "__main__":
    main()
