import traceback
from agentic_ai_os.tools.base import Tool
from agentic_ai_os.core.logger import logger


class PythonTool(Tool):
    name = "python"

    def execute(self, parameters):
        code = parameters.get("code")
        if not code:
            return {"error": "No Python code provided"}

        local_scope = {}

        try:
            exec(code, {}, local_scope)
            return {"output": str(local_scope)}
        except Exception as e:
            logger.error("PythonTool execution failed")
            return {
                "error": str(e),
                "traceback": traceback.format_exc()
            }
