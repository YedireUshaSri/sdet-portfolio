import re

def keyword_metrics(expected_keywords, response):
    """
    Calculate keyword-based precision, recall, and F1 score for an LLM response.

    Args:
        expected_keywords (list of str): Keywords expected in the response.
        response (str): LLM-generated response.

    Returns:
        dict: {
            'precision': float,
            'recall': float,
            'f1': float
        }
    """
    # Normalize response: lowercase, remove punctuation, split into words
    response_words = set(re.findall(r'\b\w+\b', response.lower()))
    expected_set = set(k.lower() for k in expected_keywords)

    true_positives = len(response_words & expected_set)
    precision = true_positives / len(response_words) if response_words else 0.0
    recall = true_positives / len(expected_set) if expected_set else 0.0
    f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0

    return {
        'precision': precision,
        'recall': recall,
        'f1': f1
    }
