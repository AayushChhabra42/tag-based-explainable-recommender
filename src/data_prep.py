import pandas as pd
import numpy as np

def load_data(items_path, ratings_path):
    """
    Load items and ratings data from CSV files.
    """
    items_df = pd.read_csv(items_path)
    ratings_df = pd.read_csv(ratings_path)
    return items_df, ratings_df

def normalize_ratings(ratings_df):
    """
    Normalize ratings to be within [-1, 1].
    Assuming original ratings are on a 1-5 scale.
    """
    # Formula: (r - 3) / 2
    # 1 -> -1.0
    # 2 -> -0.5
    # 3 -> 0.0
    # 4 -> 0.5
    # 5 -> 1.0
    ratings_df['normalized_rating'] = (ratings_df['rating'] - 3) / 2
    return ratings_df

def get_item_tags(items_df):
    """
    Parse tags from the items dataframe.
    Tags are assumed to be pipe-separated strings in the 'tags' column.
    Returns a dictionary mapping item_id to a set of tags.
    """
    item_tags = {}
    for _, row in items_df.iterrows():
        tags = set(row['tags'].split('|'))
        item_tags[row['item_id']] = tags
    return item_tags

def get_all_tags(items_df):
    """
    Get a set of all unique tags across all items.
    """
    all_tags = set()
    for _, row in items_df.iterrows():
        tags = row['tags'].split('|')
        all_tags.update(tags)
    return all_tags
