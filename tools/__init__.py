from agentic_ai_os.tools.python_tool import PythonTool
from agentic_ai_os.tools.shell_tool import ShellTool
from agentic_ai_os.tools.file_tool import FileTool

TOOL_REGISTRY = {
    "python": PythonTool(),
    "shell": ShellTool(),
    "file": FileTool()
}