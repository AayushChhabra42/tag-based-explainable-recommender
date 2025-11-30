# Tag Based Rec Sys

### Paper Link: https://dl.acm.org/doi/pdf/10.1145/3331184.3331211

Set-based recommendation technique outlined in the source is designed to achieve transparency, scrutability, and explainability by explicitly modeling user preferences based on semantic categories (tags) rather than complex, implicit item-level feedback.


## Data Prep
The `data_prep` module provides utility functions for loading item and rating data from CSV files, normalizing ratings to a [-1, 1] scale, and extracting/managing item tags from the item data.

## Explanations
The `explanations` module generates explanations for user preferences based on the calculated tag weights and item tags.

## Recommendation
The `recommendation` module generates recommendations for items based on the calculated tag weights and item tags.

## User Model
The `user_model` module is responsible for quantifying a user's preferences based on their ratings. It includes functions to `calculate_tag_appeal` (average rating for items with a specific tag), `calculate_tag_weights` (preference for a tag relative to a neutral rating), and `calculate_interaction_weights` (preference for combinations of tags, representing more complex preferences).

## Main
The `main.py` script is the entry point of the application. It loads the data, normalizes the ratings, and then uses the user model to generate recommendations for items.