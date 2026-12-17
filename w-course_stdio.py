"""Run a course MCP server over stdio for the notebooks."""
import os
import runpy
import sys
from pathlib import Path

if __name__ == "__main__":
    cases = Path(__file__).resolve().parent / "english/03-practice/03_tools/02_mcp/cases"
    server = {
        "demo": "00_mcp-server-demo/w-mcp_demo_server.py",
        "time": "00_mcp-server-demo/w-time_mcp_server.py",
        "weather": "01_weather-mcp-server/w-openweather_mcp_server.py",
        "file": "02_file-mcp-server/w-file_workbench_mcp_server.py",
    }[sys.argv[1]]
    os.environ["FILE_MCP_STATE_DIR"] = str(Path.cwd().parent / "state")
    runpy.run_path(str(cases / server))["mcp"].run(transport="stdio")
