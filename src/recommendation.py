import numpy as np
import pandas as pd

def calculate_item_tag_probability(item_tags, all_tags, alpha=0.9, beta=0.1):
    """
    Estimate P(t|theta_i) using a smoothed Bernoulli distribution.
    If tag is present, prob = alpha.
    If tag is absent, prob = beta.
    """
    item_probs = {}
    
    for item_id, tags in item_tags.items():
        probs = {}
        for tag in all_tags:
            if tag in tags:
                probs[tag] = alpha
            else:
                probs[tag] = beta
        item_probs[item_id] = probs
        
    return item_probs

def calculate_ranking_score(tag_weights, item_probs_i):
    """
    Calculate the ranking score for a single item using Log Odds Ratio.
    Score = Sum(w_t * log(P(t|theta_i) / (1 - P(t|theta_i))))
    """
    score = 0.0
    for tag, weight in tag_weights.items():
        if tag in item_probs_i:
            p = item_probs_i[tag]
            # Avoid log(0)
            p = max(0.001, min(0.999, p))
            log_odds = np.log(p / (1 - p))
            score += weight * log_odds
    return score

def get_recommendations(tag_weights, item_tags, all_tags, items_df, rated_item_ids, top_k=5):
    """Generate ranked list of recommendations for items.
    If no unrated items are available, fallback to recommending top items based on scores.
    """
    # Pre-calculate item probabilities
    item_probs = calculate_item_tag_probability(item_tags, all_tags)

    recommendations = []
    # First, try to recommend only unrated items
    for item_id in item_tags.keys():
        if item_id in rated_item_ids:
            continue
        score = calculate_ranking_score(tag_weights, item_probs[item_id])
        title = items_df[items_df['item_id'] == item_id]['title'].values[0]
        recommendations.append({
            'item_id': item_id,
            'title': title,
            'score': score,
            'tags': list(item_tags[item_id])
        })

    # Fallback: if no recommendations (all items rated), consider all items
    if not recommendations:
        for item_id in item_tags.keys():
            score = calculate_ranking_score(tag_weights, item_probs[item_id])
            title = items_df[items_df['item_id'] == item_id]['title'].values[0]
            recommendations.append({
                'item_id': item_id,
                'title': title,
                'score': score,
                'tags': list(item_tags[item_id])
            })

    # Sort by score descending and return top_k
    recommendations.sort(key=lambda x: x['score'], reverse=True)
    return recommendations[:top_k]
