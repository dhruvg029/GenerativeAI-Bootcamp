docker build -t terminal_server_sse .

docker run --rm -p 8081:8081 -v "D:/Udemy Material/Generative AI/6-Model-Context-Protocol/6-MCP-Client-with-SSE/workspace:/root/mcp/workspace" terminal_server_sse