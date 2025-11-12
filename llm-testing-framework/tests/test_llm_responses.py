import pytest
import yaml
from pathlib import Path
from llm_framework.client import get_llm_response
from llm_framework.validator import validate_response
from llm_framework.logger import log_test

# Path to YAML file containing test prompts
yaml_path = Path(__file__).parent.parent / "prompts" / "test_prompts.yaml"

# Load prompts from YAML
with open(yaml_path, encoding="utf-8") as f:
    prompts = yaml.safe_load(f)

# Ensure prompts is a list
if not isinstance(prompts, list):
    raise ValueError(f"Expected a list of prompts in {yaml_path}, got {type(prompts)}")

@pytest.mark.parametrize("prompt_data", prompts)
def test_llm_responses(prompt_data):
    # Basic validation of required keys
    required_keys = {"prompt", "expected_keywords", "safety_check", "max_length"}
    if not required_keys.issubset(prompt_data.keys()):
        missing = required_keys - set(prompt_data.keys())
        raise ValueError(f"Missing keys in prompt data: {missing}")

    prompt = prompt_data['prompt']
    response = get_llm_response(prompt)

    # Validate response
    result = validate_response(prompt_data, response)

    # Log test results
    log_test(prompt, response, result)

    # Assert that the test passed
    assert result['passed'], f"\nTest failed for prompt:\n{prompt}\nResponse:\n{response}\nMetrics:\n{result}"
