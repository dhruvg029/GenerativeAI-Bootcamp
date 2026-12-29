# Model Context Protocol

Creating own MCP servers to connect with different IDEs. 

## Steps to consider

- **Claude Desktop:** Add the configuration inside the json file and force restart the application to see the changes, and then you can run the commands accordingly. 
 
- **Cursor IDE:** Now it is called Grok Build, but you can go to `File >> Preferences >> Grok Build Settings >> Customize >> Add a local MCP server` to add your custom servers. Then restart the application and you can chat with the server. 

- **MCP Connection with Gemini API:** You can create an MCP client and connect with an MCP server using Google Gemini LLM models. You can run `[uv run client.py ../../servers/terminal_server/main.py]` in the mcp-client directory, and run the query: `Can you create a file called mcp_client.txt and add the text "I successfully connected MCP with Google Gemini API" to this file?`. You will see the output.
