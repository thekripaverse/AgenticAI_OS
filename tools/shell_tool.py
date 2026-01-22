import subprocess
from agentic_ai_os.tools.base import Tool
from agentic_ai_os.core.logger import logger


class ShellTool(Tool):
    name = "shell"

    def execute(self, parameters):
        command = parameters.get("command")
        if not command:
            return {"error": "No shell command provided"}

        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=10
            )
            return {
                "output": result.stdout,
                "error": result.stderr if result.stderr else None
            }
        except Exception as e:
            logger.error("ShellTool execution failed")
            return {"error": str(e)}
