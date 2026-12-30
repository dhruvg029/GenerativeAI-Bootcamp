# Model Context Protocol

Creating own MCP servers to connect with different IDEs. 

## Steps to consider

- **Claude Desktop:** Add the configuration inside the json file and force restart the application to see the changes, and then you can run the commands accordingly. 

- **Cursor IDE:** Now it is called Grok Build, but you can go to `File >> Preferences >> Grok Build Settings >> Customize >> Add a local MCP server` to add your custom servers. Then restart the application and you can chat with the server. 

- **MCP Connection with Gemini API:** You can create an MCP client and connect with an MCP server using Google Gemini LLM models. You can run `[uv run client.py ../../servers/terminal_server/main.py]` in the mcp-client directory, and run the query: `Can you create a file called mcp_client.txt and add the text "I successfully connected MCP with Google Gemini API" to this file?`.

- **MCP with Docker:** Create a dockerfile and run `docker build -t <docker_image_name> .` in the `4-Docker-MCP-Server/terminal_server` directory (wherever your MCP server code is present). Then you can run the server after updating the claude desktop json file with this below config. `Just change the workspace directory`. After running, you can just type `"Can you create a file called docker_mcp_testing.txt and add the text "Hello! My name is Dhruv Gupta 🙂" to this file?"` in claude and will run!
```
"terminal_server": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "--init",
        "-e",
        "DOCKER_CONTAINER=true",
        "-v", "D:/Udemy Material/Generative AI/6-Model-Context-Protocol/4-Docker-MCP-Server/workspace:/root/workspace",
        "terminal_server_docker"
      ]
    }
```
---

- **MCP with Langchain MCP Adapters:** Make sure you are using the `mcp<2` version for `langchain_mcp_adapters` library to work succesfully! After creating the MCP client, run the command `uv run langchain_mcp_client.py ../../servers/terminal_server/main.py` to connect with your same MCP server. The server will ask for queries to run!!
<div align = "center">
 <img width="1200" height="500" alt="image" src="https://github.com/user-attachments/assets/9edcc0aa-6b92-4609-917d-ec8429c94d55" />
</div>

To enable multiple server support, `config.json` must be created where you put your MCP Servers configuration and can be used for MCP client. A list of MCP servers can be referred from [here](https://github.com/modelcontextprotocol/servers/tree/main). Create a docker image of whatever server you wanna use. In this case, "Fetch MCP server" is used, alongside the previously made image `terminal_server_docker`.
<div align = "center">
 <img width="1200" height="500" alt="image" src="https://github.com/user-attachments/assets/dd6d986f-8806-4d68-bbf5-e91f317deaf8" />
</div>

---

- **MCP with SSE configuration:** To connect a remote MCP server locally, SEE can be handy. Dockerize the servers, and then run the command `uv run client_sse.py http://127.0.0.1:8081/sse` on a different terminal, while your docker is running with port 8081 using `docker run --rm -p 8081:8081 -v "D:/Udemy Material/Generative AI/6-Model-Context-Protocol/6-MCP-Client-with-SSE/workspace:/root/mcp/workspace" terminal_server_sse` or whatever your path of the workspace is.

<div align = "center">
<img width="1200" height="500" alt="image" src="https://github.com/user-attachments/assets/23d0d282-1812-44fe-8971-7e780e21b65b" />
</div>

You can also deploy with in an EC2 instance in AWS. Just install docker in the EC2 CLI and build docker image in the environment itself.
