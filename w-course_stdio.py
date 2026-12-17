"""Keep the original entry point for the LangChain notebooks."""
import runpy
from pathlib import Path

if __name__ == "__main__":
    script = Path(__file__).parent / "english/03-practice/03_tools/02_mcp/cases/w-course_stdio.py"
    runpy.run_path(str(script), run_name="__main__")
