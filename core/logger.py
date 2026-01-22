import logging
from rich.logging import RichHandler
from agentic_ai_os.core.config import CONFIG


def setup_logger():
    logging.basicConfig(
        level=CONFIG.log_level,
        format="%(message)s",
        handlers=[RichHandler()]
    )
    return logging.getLogger("AgenticAIOS")


logger = setup_logger()
