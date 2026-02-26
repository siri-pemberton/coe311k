import re
import random
import string
import json
from typing import List, Set, Dict, Tuple
from itertools import combinations
import requests

class IdeaGenerator:
    """
    An idea generator that creates new words from English alphabet conventions,
    checks if they exist, and combines definitions to create new meanings.
    """
    
    def __init__(self, existing_words_file: str = "existing_words.json", 
                 ideas_file: str = "ideas_definitions.json"):
        """
        Initialize the generator with existing words and ideas/definitions.
        
        Args:
            existing_words_file: Path to file containing existing English words
            ideas_file: Path to file containing ideas and their definitions
        """
        self.existing_words = self._load_words(existing_words_file)
        self.ideas_definitions = self._load_ideas(ideas_file)
        self.generated_words = {}  # {word: meaning}
        self.alphabet = string.ascii_lowercase
        self.common_patterns = self._init_patterns()
    
    def _load_words(self, filepath: str) -> Set[str]:
        """Load existing English words from file."""
        try:
            with open(filepath, 'r') as f:
                return set(json.load(f))
        except FileNotFoundError:
            print(f"Warning: {filepath} not found. Creating empty word set.")
            return set()
    
    def _load_ideas(self, filepath: str) -> Dict[str, str]:
        """Load ideas and their definitions from file."""
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Warning: {filepath} not found. Using default ideas.")
            return self._get_default_ideas()
    
    def _get_default_ideas(self) -> Dict[str, str]:
        """Provide default ideas and definitions."""
        return {
            "joy": "a feeling of great pleasure and happiness",
            "wonder": "a feeling of amazement and admiration",
            "growth": "the process of increasing or developing",
            "light": "natural agent that makes things visible",
            "connection": "a relationship or association between people or things",
            "flow": "the continuous movement of something",
            "create": "to cause something to come into being",
            "explore": "to travel through or investigate",
            "harmony": "the state of being in agreement",
            "transform": "to change in nature or form",
            "inspire": "to fill with creative or exalted feeling",
            "discover": "to find or learn something new",
            "resilience": "capacity to recover from difficulties",
            "balance": "a state of equilibrium",
            "evolve": "to develop gradually"
        }
    
    def _init_patterns(self) -> List[str]:
        """Initialize common English phonetic patterns."""
        return [
            "tion", "ing", "ly", "er", "est", "ous", "ful", "less",
            "ness", "ment", "able", "ible", "ity", "ive", "al", "ic",
            "ish", "ism", "ist", "ize", "ate", "ure", "age", "ade",
            "ance", "ence", "ante", "ent", "or", "ar", "ary"
        ]
    
    def word_exists(self, word: str) -> bool:
        """
        Check if a word already exists in the English language.
        
        Args:
            word: The word to check
            
        Returns:
            True if word exists, False otherwise
        """
        word_lower = word.lower()
        
        # Check in loaded existing words
        if word_lower in self.existing_words:
            return True
        
        # Check in generated words
        if word_lower in self.generated_words:
            return True
        
        return False
    
    def generate_word(self, length: int = None, max_attempts: int = 100) -> str:
        """
        Generate a new word that doesn't exist.
        
        Args:
            length: Desired word length (if None, random between 3-12)
            max_attempts: Maximum attempts to generate unique word
            
        Returns:
            A new unique word
        """
        if length is None:
            length = random.randint(3, 12)
        
        for attempt in range(max_attempts):
            word = self._generate_random_word(length)
            
            if not self.word_exists(word):
                return word
        
        print(f"Could not generate unique word after {max_attempts} attempts")
        return None
    
    def _generate_random_word(self, length: int) -> str:
        """Generate a random word-like string following English conventions."""
        word = ""
        
        # Start with consonant more often (80% chance)
        consonants = [c for c in self.alphabet if c not in 'aeiou']
        vowels = 'aeiou'
        
        for i in range(length):
            if i == 0:
                # First letter often consonant
                word += random.choice(consonants if random.random() < 0.8 else vowels)
            else:
                # Alternate pattern but not strictly
                if word[-1] in vowels:
                    word += random.choice(consonants if random.random() < 0.7 else vowels)
                else:
                    word += random.choice(vowels if random.random() < 0.6 else consonants)
        
        # Apply common English patterns with 30% probability
        if random.random() < 0.3:
            word = self._apply_pattern(word)
        
        return word
    
    def _apply_pattern(self, word: str) -> str:
        """Apply common English phonetic patterns to a word."""
        if len(word) > 2:
            pattern = random.choice(self.common_patterns)
            # Replace last 1-3 characters with pattern
            replace_count = random.randint(1, min(3, len(word)))
            word = word[:-replace_count] + pattern
        return word
    
    def combine_ideas(self, idea_count: int = 2) -> Tuple[str, str]:
        """
        Combine random ideas to create a new composite meaning.
        
        Args:
            idea_count: Number of ideas to combine
            
        Returns:
            Tuple of (combined_word_name, combined_definition)
        """
        ideas_list = list(self.ideas_definitions.items())
        
        if len(ideas_list) < idea_count:
            print(f"Not enough ideas to combine. Available: {len(ideas_list)}")
            return None, None
        
        # Select random ideas
        selected = random.sample(ideas_list, idea_count)
        idea_names = [idea[0] for idea in selected]
        idea_defs = [idea[1] for idea in selected]
        
        # Create composite word name
        composite_name = self._merge_words(idea_names)
        
        # Create composite definition
        composite_def = self._merge_definitions(idea_names, idea_defs)
        
        return composite_name, composite_def
    
    def _merge_words(self, words: List[str]) -> str:
        """Merge multiple words into one using portmanteau technique."""
        if not words:
            return ""
        
        if len(words) == 1:
            return words[0]
        
        # Simple portmanteau: take beginning of first, end of others
        merged = words[0][:len(words[0])//2]
        
        for word in words[1:]:
            # Take from middle or end of word
            start_idx = len(word) // 3
            merged += word[start_idx:]
        
        return merged
    
    def _merge_definitions(self, idea_names: List[str], definitions: List[str]) -> str:
        """Merge multiple definitions into a coherent new meaning."""
        if not idea_names or not definitions:
            return ""
        
        # Create a composite definition
        composite = f"A synthesis of {' and '.join(idea_names)}: "
        
        # Combine definitions
        composite += ". ".join(definitions)
        
        # Add synthesis interpretation
        composite += f". This represents the unique intersection where {idea_names[0]} meets {idea_names[-1]}."
        
        return composite
    
    def generate_new_idea_word(self, add_to_dictionary: bool = True) -> Tuple[str, str]:
        """
        Generate a complete new idea with word and meaning.
        
        Args:
            add_to_dictionary: Whether to add the new word to generated words
            
        Returns:
            Tuple of (word, meaning)
        """
        # Generate new word
        new_word = self.generate_word()
        
        if new_word is None:
            return None, None
        
        # Combine ideas to create meaning
        idea_word, meaning = self.combine_ideas(random.randint(2, 3))
        
        if add_to_dictionary:
            self.generated_words[new_word] = meaning
        
        return new_word, meaning
    
    def generate_batch(self, count: int = 10) -> List[Tuple[str, str]]:
        """
        Generate a batch of new idea-words.
        
        Args:
            count: Number of idea-words to generate
            
        Returns:
            List of (word, meaning) tuples
        """
        batch = []
        
        for _ in range(count):
            word, meaning = self.generate_new_idea_word()
            if word:
                batch.append((word, meaning))
        
        return batch
    
    def display_generated_words(self):
        """Display all generated words with their meanings."""
        print("\n" + "="*80)
        print("GENERATED IDEA-WORDS")
        print("="*80)
        
        for i, (word, meaning) in enumerate(self.generated_words.items(), 1):
            print(f"\n{i}. {word.upper()}")
            print(f"   Definition: {meaning}")
    
    def save_generated_words(self, filepath: str = "generated_words.json"):
        """Save generated words to file."""
        with open(filepath, 'w') as f:
            json.dump(self.generated_words, f, indent=2)
        print(f"Generated words saved to {filepath}")
    
    def validate_generation(self, word: str) -> Dict[str, any]:
        """
        Validate a generated word with comprehensive checks.
        
        Args:
            word: Word to validate
            
        Returns:
            Dictionary with validation results
        """
        return {
            "word": word,
            "length": len(word),
            "starts_with_consonant": word[0] not in 'aeiou',
            "has_vowels": any(c in 'aeiou' for c in word),
            "has_consonants": any(c not in 'aeiou' for c in word),
            "is_pronounceable": self._is_pronounceable(word),
            "already_exists": self.word_exists(word),
            "validity": not self.word_exists(word)  # Valid if doesn't exist
        }
    
    def _is_pronounceable(self, word: str) -> bool:
        """Check if word follows pronounceable patterns."""
        # Check for too many consonants in a row (more than 3)
        consonants_in_row = 0
        for char in word:
            if char not in 'aeiou':
                consonants_in_row += 1
                if consonants_in_row > 3:
                    return False
            else:
                consonants_in_row = 0
        return True
