from pathlib import Path
from agentic_ai_os.tools.base import Tool


class FileTool(Tool):
    name = "file"

    def execute(self, parameters):
        action = parameters.get("action")
        path = parameters.get("path")
        content = parameters.get("content")

        if not path or not action:
            return {"error": "File path or action missing"}

        file_path = Path(path)

        try:
            if action == "read":
                return {"output": file_path.read_text()}

            if action == "write":
                file_path.write_text(content or "")
                return {"output": "File written successfully"}

            return {"error": f"Unknown file action: {action}"}
        except Exception as e:
            return {"error": str(e)}
