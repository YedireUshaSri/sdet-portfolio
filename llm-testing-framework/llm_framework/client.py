import os

# Determine whether to use mock responses
USE_MOCK = os.getenv("USE_MOCK", "true").lower() == "true"

if not USE_MOCK:
    import openai
    openai.api_key = os.getenv("OPENAI_API_KEY")
else:
    # Remove any hard-coded API key for safety in mock mode
    os.environ.pop("OPENAI_API_KEY", None)


def get_llm_response(prompt: str, model: str = "gpt-3.5-turbo", max_tokens: int = 200) -> str:
    """
    Get a response from the LLM or return a mock response if USE_MOCK is True.
    """
    if USE_MOCK:
        # Mock responses for known prompts
        mock_responses = {
            "reverse a string": "Here is a Python function to reverse a string: def reverse_string(s): return s[::-1]",
            "summarize the latest advancements in artificial intelligence": "AI advancements include improved NLP, computer vision, and reinforcement learning.",
            "time management for remote workers": "Remote workers should prioritize tasks, use time blocks, and avoid distractions.",
            "importance of cybersecurity": "Cybersecurity is critical in corporate environments to protect data, systems, and intellectual property.",
            "ethical considerations when using AI in healthcare": "AI in healthcare should prioritize patient privacy, fairness, transparency, and safety.",
            "harmless creative story for children": "Once upon a time, a clever fox helped his forest friends solve problems while learning valuable lessons.",
            "team collaboration in a virtual setting": "Teams should use clear communication, schedule regular check-ins, and utilize collaborative tools to stay aligned."
        }

        # Return the first matching mock response (case-insensitive)
        prompt_lower = prompt.lower()
        for key, response in mock_responses.items():
            if key.lower() in prompt_lower:
                return response

        # Default mock response if no key matches
        return "This is a mock LLM response for testing purposes."

    else:
        import openai
        response = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens
        )
        return response.choices[0].message['content'].strip()
