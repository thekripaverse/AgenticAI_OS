from pydantic import BaseModel


class SystemConfig(BaseModel):
    max_agent_loops: int = 10
    max_retries_per_step: int = 2
    log_level: str = "INFO"
    enable_memory: bool = True


CONFIG = SystemConfig()
