from enum import Enum


class FailureType(str, Enum):
    PLANNING_FAILED = "planning_failed"
    EXECUTION_FAILED = "execution_failed"
    RETRY_LIMIT_EXCEEDED = "retry_limit_exceeded"
    UNKNOWN_ACTION = "unknown_action"
    EMPTY_PLAN = "empty_plan"


class FailureReport:
    def __init__(self, failure_type: FailureType, message: str):
        self.failure_type = failure_type
        self.message = message

    def __str__(self):
        return f"[{self.failure_type}] {self.message}"
