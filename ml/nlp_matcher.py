import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ProfileMatcher:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english')

    def match_profiles(self, query: str, profiles: list[str]):
        """
        Calculates similarity between a query (e.g., project requirements) 
        and a list of profiles (e.g., student skills).
        """
        if not profiles:
            return []
        
        # Fit and transform the profiles
        tfidf_matrix = self.vectorizer.fit_transform(profiles)
        
        # Transform the query
        query_vec = self.vectorizer.transform([query])
        
        # Calculate cosine similarity
        similarities = cosine_similarity(query_vec, tfidf_matrix).flatten()
        
        # Return indices sorted by similarity score (descending)
        ranked_indices = np.argsort(similarities)[::-1]
        
        return [(index, similarities[index]) for index in ranked_indices]

# Example usage
if __name__ == "__main__":
    matcher = ProfileMatcher()
    query = "Looking for a student with React, Node.js and AI knowledge."
    profiles = [
        "I am a frontend developer with React and Tailwind skills.",
        "Full stack developer. React, Node.js, and some AI/ML experience.",
        "Data scientist proficient in Python, Scikit-learn, and NLP."
    ]
    results = matcher.match_profiles(query, profiles)
    print("Match Results:", results)
