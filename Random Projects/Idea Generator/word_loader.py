import json
import urllib.request
from typing import Set

class WordLoader:
    """
    Utility class to load existing English words from various sources.
    """
    
    @staticmethod
    def load_from_file(filepath: str) -> Set[str]:
        """Load words from a local text file (one word per line)."""
        words = set()
        try:
            with open(filepath, 'r') as f:
                for line in f:
                    word = line.strip().lower()
                    if word and len(word) > 1:
                        words.add(word)
            print(f"Loaded {len(words)} words from {filepath}")
        except FileNotFoundError:
            print(f"File not found: {filepath}")
        return words
    
    @staticmethod
    def load_from_url(url: str) -> Set[str]:
        """Load words from a URL."""
        words = set()
        try:
            with urllib.request.urlopen(url) as response:
                for line in response:
                    word = line.decode('utf-8').strip().lower()
                    if word and len(word) > 1:
                        words.add(word)
            print(f"Loaded {len(words)} words from {url}")
        except Exception as e:
            print(f"Error loading from URL: {e}")
        return words
    
    @staticmethod
    def save_to_json(words: Set[str], filepath: str):
        """Save words to JSON file."""
        with open(filepath, 'w') as f:
            json.dump(list(words), f, indent=2)
        print(f"Saved {len(words)} words to {filepath}")
    
    @staticmethod
    def create_common_words_file(filepath: str = "existing_words.json"):
        """Create a JSON file with common English words."""
        # Common English words - you can expand this list
        common_words = [
            "the", "be", "to", "of", "and", "a", "in", "that", "have", "i",
            "it", "for", "not", "on", "with", "he", "as", "you", "do", "at",
            "this", "but", "his", "by", "from", "they", "we", "say", "her", "she",
            "or", "an", "will", "my", "one", "all", "would", "there", "their", "what",
            "so", "up", "out", "if", "about", "who", "get", "which", "go", "me",
            "when", "make", "can", "like", "time", "no", "just", "him", "know", "take",
            "people", "into", "year", "your", "good", "some", "could", "them", "see", "other",
            "than", "then", "now", "look", "only", "come", "its", "over", "think", "also",
            "back", "after", "use", "two", "how", "our", "work", "first", "well", "way",
            "even", "new", "want", "because", "any", "these", "give", "day", "most", "us",
            "is", "was", "are", "been", "being", "has", "had", "having", "does", "did",
            "doing", "would", "could", "should", "may", "might", "must", "shall", "hello",
            "world", "python", "code", "program", "computer", "software", "data", "algorithm",
            "function", "class", "variable", "string", "number", "list", "dictionary"
        ]
        
        with open(filepath, 'w') as f:
            json.dump(common_words, f, indent=2)
        print(f"Created {filepath} with {len(common_words)} common words")
        return common_words
