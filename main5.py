# Required Packages: pandas, requests
# Install via: pip install pandas requests

import pandas as pd
import io
import requests

def mapper(data):
    # --- Step 2: Map Method ---
    # Input: series of lines
    # Output: list of tuples (movie_id, rating)
    mapped_values = []
    for index, row in data.iterrows():
        # Emit: movie_id and the specific rating
        mapped_values.append((row['movie_id'], row['rating']))
    return mapped_values

def reducer(mapped_values):
    # --- Step 3: Reduce Method ---
    # Input: Shuffled list of (movie_id, rating)
    # Output: {movie_id: average_rating}
    movie_ratings_sum = {}
    movie_counts = {}
    for movie_id, rating in mapped_values:
        if movie_id not in movie_ratings_sum:
            movie_ratings_sum[movie_id] = 0
            movie_counts[movie_id] = 0
        movie_ratings_sum[movie_id] += rating
        movie_counts[movie_id] += 1
        
    averages = {
        m_id: movie_ratings_sum[m_id] / movie_counts[m_id]
        for m_id in movie_ratings_sum
    }
    return averages

def main():
    # --- Step 1: Load Publicly Available Data (MovieLens 100k) ---
    print("Loading MovieLens dataset...")
    url = "https://files.grouplens.org/datasets/movielens/ml-100k/u.data"
    s = requests.get(url).content
    
    # Dataset columns: user_id, item_id (movie_id), rating, timestamp
    df = pd.read_csv(io.StringIO(s.decode('utf-8')), sep='\t',
                     names=['user_id', 'movie_id', 'rating', 'timestamp'])
                     
    # --- Execution ---
    print("Mapping data...")
    mapped_data = mapper(df)
    
    print("Reducing data...")
    average_ratings = reducer(mapped_data)
    
    # Convert to DataFrame for clean display
    result_df = pd.DataFrame(list(average_ratings.items()),
                             columns=['Movie ID', 'Average Rating'])
                             
    print("\n--- Average Ratings (First 10 Movies) ---")
    print(result_df.head(10).to_string(index=False))

if __name__ == "__main__":
    main()