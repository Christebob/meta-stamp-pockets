# Runs the stdio bridge to the hosted Meta-Stamp MCP server.
# No dependencies beyond the Python standard library.
FROM python:3.12-slim
WORKDIR /app
COPY bridge/metastamp_mcp_bridge.py /app/metastamp_mcp_bridge.py
ENV PYTHONUNBUFFERED=1
ENTRYPOINT ["python3", "/app/metastamp_mcp_bridge.py"]
