from loguru import logger
from pathlib import Path

# Ensure the reports directory exists
log_dir = Path("reports")
log_dir.mkdir(parents=True, exist_ok=True)

# Configure logger
logger.add(
    log_dir / "llm_test.log",
    rotation="1 MB",      # Rotate after 1 MB
    level="INFO",         # Log level
    retention="7 days",   # Keep logs for 7 days
    encoding="utf-8"
)


def log_test(prompt: str, response: str, result: dict):
    """
    Log the LLM test details: prompt, response, and evaluation metrics.
    """
    logger.info("\n--- LLM Test Start ---")
    logger.info("Prompt:\n{}", prompt)
    logger.info("Response:\n{}", response)
    logger.info("Metrics:\n{}", result)
    logger.info("--- LLM Test End ---\n")
