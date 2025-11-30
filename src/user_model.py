import pandas as pd
import numpy as np

def calculate_tag_appeal(ratings_df, item_tags, all_tags):
    """
    Calculate the average appeal (r^t) for each tag.
    Returns a dictionary mapping tag to average rating.
    """
    tag_appeals = {}
    
    # Create a helper to quickly look up ratings by item_id
    item_ratings = ratings_df.set_index('item_id')['normalized_rating'].to_dict()
    
    for tag in all_tags:
        # Identify set of rated items labeled with that tag (It)
        rated_items_with_tag = []
        for item_id, tags in item_tags.items():
            if tag in tags and item_id in item_ratings:
                rated_items_with_tag.append(item_ratings[item_id])
        
        if rated_items_with_tag:
            # Calculate mean rating
            tag_appeals[tag] = np.mean(rated_items_with_tag)
        else:
            # Handle case where no items with this tag have been rated
            # For now, we can assign a neutral appeal or None
            tag_appeals[tag] = 0.0 
            
    return tag_appeals

def calculate_tag_weights(tag_appeals, neutral_rating=0.0):
    """
    Calculate preference weight (w^t) for each tag.
    w^t = r^t - r_mu
    """
    tag_weights = {}
    for tag, appeal in tag_appeals.items():
        tag_weights[tag] = appeal - neutral_rating
    return tag_weights

def calculate_interaction_weights(ratings_df, item_tags, all_tags, tag_weights, neutral_rating=0.0):
    """
    Model pairwise set interactions (Pseudo Tags).
    This is a simplified implementation. 
    For each pair of tags (ta, tb), we could calculate the appeal of items containing BOTH tags.
    """
    interaction_weights = {}
    
    # Convert all_tags to a list to iterate pairs
    tags_list = list(all_tags)
    
    item_ratings = ratings_df.set_index('item_id')['normalized_rating'].to_dict()

    for i in range(len(tags_list)):
        for j in range(i + 1, len(tags_list)):
            ta = tags_list[i]
            tb = tags_list[j]
            pair_key = tuple(sorted((ta, tb)))
            
            # Find items with both tags
            rated_items_with_pair = []
            for item_id, tags in item_tags.items():
                if ta in tags and tb in tags and item_id in item_ratings:
                    rated_items_with_pair.append(item_ratings[item_id])
            
            if rated_items_with_pair:
                pair_appeal = np.mean(rated_items_with_pair)
                # Weight for interaction could be defined in various ways.
                # Here we just calculate it similar to single tags: appeal - neutral
                # In a more complex model, this might be residual appeal after accounting for individual tag weights.
                interaction_weights[pair_key] = pair_appeal - neutral_rating
            else:
                interaction_weights[pair_key] = 0.0
                
    return interaction_weights
