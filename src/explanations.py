import pandas as pd
import random

def get_representative_example(tag, item_tags, items_df, ratings_df=None, positive=True):
    """
    Find a representative example item for a tag.
    If ratings_df is provided, try to find an item the user actually rated.
    """
    candidate_items = []
    
    # Find all items with this tag
    for item_id, tags in item_tags.items():
        if tag in tags:
            candidate_items.append(item_id)
            
    if not candidate_items:
        return None
        
    # If we have ratings, try to find a rated item that matches the preference direction
    if ratings_df is not None:
        rated_items = ratings_df[ratings_df['item_id'].isin(candidate_items)]
        if not rated_items.empty:
            # If positive preference, look for high rated items, else low rated
            if positive:
                best_item = rated_items.loc[rated_items['rating'].idxmax()]
            else:
                best_item = rated_items.loc[rated_items['rating'].idxmin()]
            
            item_id = best_item['item_id']
            title = items_df[items_df['item_id'] == item_id]['title'].values[0]
            return title

    # Fallback: just pick a random item with the tag
    item_id = random.choice(candidate_items)
    title = items_df[items_df['item_id'] == item_id]['title'].values[0]
    return title

def generate_explanations(tag_weights, item_tags, items_df, ratings_df=None):
    """
    Generate natural language explanations for tag preferences.
    Returns a list of dictionaries containing the statement and tag info.
    """
    explanations = []
    
    for tag, weight in tag_weights.items():
        if weight == 0:
            continue
            
        positive = weight > 0
        example = get_representative_example(tag, item_tags, items_df, ratings_df, positive)
        
        if positive:
            template = "You like movies that are tagged as '{tag}'"
            if example:
                template += ", such as {example}."
            else:
                template += "."
        else:
            template = "You don't like movies that are tagged as '{tag}'"
            if example:
                template += ", such as {example}."
            else:
                template += "."
                
        statement = template.format(tag=tag, example=example)
        
        explanations.append({
            'tag': tag,
            'weight': weight,
            'statement': statement,
            'example': example
        })
        
    return explanations
