import random

class SentimentEngine:
    def analyze(self, text):
        """
        Analyzes the sentiment of the text.
        Returns:
            score (float): -1.0 to 1.0
            label (str): 'positive', 'negative', 'neutral'
        """
        # TODO: Replace with actual model (e.g., VADER or BERT)
        
        # Simple mock logic for demonstration
        lower_text = text.lower()
        if 'good' in lower_text or 'great' in lower_text or ':)' in lower_text:
            score = random.uniform(0.3, 0.9)
            label = 'positive'
        elif 'bad' in lower_text or 'terrible' in lower_text or ':(' in lower_text:
            score = random.uniform(-0.9, -0.3)
            label = 'negative'
        else:
            score = random.uniform(-0.2, 0.2)
            label = 'neutral'
            
        return {
            'score': score,
            'label': label
        }
