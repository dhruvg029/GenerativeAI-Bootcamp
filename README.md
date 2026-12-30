# 🧠 Generative AI Repertoire
*A curated ledger of Generative AI concepts, frameworks, and production-ready workflows.*

![Hero Banner](https://github.com/user-attachments/assets/fd6eb936-8eb5-47a7-a079-261af01aee63)

<div align="center">

[![Python Version](https://img.shields.io/badge/Python-3.11%20%7C%203.12-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Contributions](https://img.shields.io/badge/Contributions-Welcome-brightgreen?style=flat-square)](#)

</div>

This repository contains implementations of Generative AI concepts and workflows, following courses by [Krish Naik](https://www.krishnaik.in/) on Udemy. It serves as a personal learning ledger and reference guide, and it will be updated continuously as new tools and frameworks emerge. It also consists of recent developments and changes to the Langchain framework, and the code which are in the courses and here, may vary. **Feel free to star it if you find it useful!** ⭐ 

---

## ⚙️ Requirements & Setup

To explore these projects, you need a solid understanding of Python and an enthusiasm for Generative AI terminology. 

**Environment Setup:**
It is highly recommended to use an isolated virtual environment. You can use conda through installation of [Anaconda Navigator](https://www.anaconda.com/download) but recently `uv` has been in great demand as well. You can install uv package on your local desktop using the command `pip install uv` and you are all set!

**Using Conda:**
```bash
## Clone the repository
git clone "https://github.com/your-username/GenerativeAI-Bootcamp.git"
cd GenerativeAI-Bootcamp

## Create and activate a virtual environment (Python 3.11.x or 3.12.x)
conda create -n venv python=3.11.x
conda activate venv

## Install the dependencies
pip install -r requirements.txt
```

**Using uv:**
```bash
## Clone the repository
git clone "https://github.com/your-username/GenerativeAI-Bootcamp.git"
cd GenerativeAI-Bootcamp

## Create and activate a virtual environment (Python 3.11.x or 3.12.x)
uv venv
.venv\Scripts\activate

## Install the dependencies
uv add -r requirements.txt
```

## 📂 Repository Structure

### 🦜 1) Langchain

The langchain framework in this repository is split into two primary segments to demonstrate the transition from legacy LangChain syntax to the modern ecosystem. These resources are from Udemy's [Complete Generative AI Course With Langchain and Huggingface](https://www.udemy.com/course/complete-generative-ai-course-with-langchain-and-huggingface/learn/lecture/44782435?start=150#overview) course.

🧱 **[Langchain-V1](https://github.com/dhruvg029/GenerativeAI-Bootcamp/tree/main/1-Langchain-V1):** Foundational Concepts; Legacy implementations and foundational concepts of Langchain including basic RAG concepts, retrievers, LCEL, and chatbots from scratch.

| <div align="center">📂 Concept<img width="175" height="1"/></div> | <div align="center">📝 Description<img width="600" height="1"/></div> |
| :--- | :--- |
| **📖 RAG Introduction** | Step-by-step implementation of RAG from data ingestion to vector stores. |
| **🔗 LCEL Architecture** | Easily connect components to build complex AI applications. <br><sub>*Tech:* <kbd>Prompts</kbd> <kbd>Language Models</kbd> <kbd>Output Parsers</kbd></sub> |
| **💬 Message History** | Save and manage conversational context dynamically. <br><sub>*Tech:* <kbd>RunnableWithMessageHistory</kbd> <kbd>SystemMessage</kbd></sub> |
| **🗄️ Vector Stores** | Integrate and retrieve data from databases for LLM workflows. <br><sub>*Tech:* <kbd>Chroma</kbd> <kbd>FAISS</kbd></sub> |

<br>

🚀 **[Langchain-V2](https://github.com/dhruvg029/GenerativeAI-Bootcamp/tree/main/2-Langchain-V2):** Modern & Production-Ready; Modern LangChain architecture, production-ready agents, Streamlit deployments, and advanced projects using GROQ and OLLAMA.

| <div align="center">⚡Project / 📂 Concept<img width="175" height="1"/></div> | <div align="center">💡 Description<img width="600" height="1"/></div> |
| :--- | :--- |
| **🤖 QnA Chatbots** | Conversational RAG, Document Search, and SQL-based chatbots. <br><sub>*Tech:* <kbd>Agents</kbd> <kbd>SQL Toolkit</kbd></sub> |
| **🔍 LLM Search Engine** | Agentic lookup for live web information instead of LLM guessing. <br><sub>*Tech:* <kbd>Arxiv</kbd> <kbd>Wikipedia</kbd> <kbd>DuckDuckGo</kbd></sub> |
| **📝 Text Summarization** | Streamlit app to summarize YouTube videos or Website URLs. <br><sub>*Tech:* <kbd>load_summarize_chain</kbd> <kbd>PromptTemplate</kbd></sub> |
| **🧮 MathsGPT** | Application to perform complex mathematical calculations accurately. <br><sub>*Tech:* <kbd>LLMMathChain</kbd> <kbd>StreamlitCallbackHandler</kbd></sub> |
| **🤗 Huggingface Integration**| Invoke open-source models directly using repo IDs and tokens. <br><sub>*Tech:* <kbd>HuggingFaceEndpoint</kbd></sub> |
| **📚 PDF-Query RAG** | Advanced document storage and querying using Cassandra. <br><sub>*Tech:* <kbd>AstraDB</kbd> <kbd>cassIO</kbd> <kbd>OllamaEmbeddings</kbd></sub> |
| **💻 CodeLlama Assistant** | Interactive coding assistant interface powered by REST APIs. <br><sub>*Tech:* <kbd>Gradio</kbd></sub> |
| **🎥 YT video to Blog** | Conversion of YT transcripts to Blog Structure using CrewAI. <br><sub>*Tech:* <kbd>CrewAI</kbd> <kbd>YouTubeTranscriptAPI</kbd> </sub>
| **⚖️ Hybrid Search** | Combines keyword and vector search for better retrieval accuracy. <br><sub>*Tech:* <kbd>Pinecone</kbd> <kbd>HybridSearchRetriever</kbd></sub> |
| **🕸️ Graph Databases** | Knowledge graph creation and querying using Cypher language. <br><sub>*Tech:* <kbd>Neo4j</kbd> <kbd>GraphCypherQAChain</kbd></sub> |
| **⚙️ Fine Tuning LLMs** | Deep dive into training and optimizing model weights. <br><sub>*Tech:* <kbd>LoRA</kbd> <kbd>QLoRA</kbd> <kbd>Lamini API</kbd></sub> |
| **🔄 LangGraph** | State machine graphs to build robust, multi-agent AI systems. <br><sub>*Tech:* <kbd>StateGraph</kbd> <kbd>Nodes & Edges</kbd></sub> |

---

### ✨ 2) Google Gemini

This part consists of different projects created with the help of Gemini open source models. The idea is to use them using the `google.generativeai` library, and configure using the `GOOGLE_API_KEY`. These resources are from Udemy's [Building Gen AI App 12+ Hands-on Projects with Gemini Pro](https://www.udemy.com/course/building-gen-ai-app-end-to-end-projects-with-gemini-pro) course.

| <div align="center">🚀 Project<img width="175" height="1"/></div> | <div align="center">📝 Description<img width="600" height="1"/></div> |
| :--- | :--- |
| **🤖 LIM-LLM Application** | Streamlit apps using Gemini flash models for text and image chat. |
| **💬 Conversational Chatbot** | Chatbot application that interacts with an LLM with history using Gemini. |
| **🧾 Invoice Extractor** | App to extract data from invoices and answer specific queries. |
| **📚 Multiple PDF Chatbot** | Upload multiple PDFs and query seamlessly using <kbd>FAISS</kbd> and Gemini. |
| **🔍 Document QnA** | Simple <kbd>RAG</kbd> application for document-based QnA using the Gemini model. |
| **🗄️ Text-to-SQL-Querying** | Utilizes <kbd>sqlite3</kbd> to interact with an SQL database and display query outputs. |
| **📄 Resume ATS System** | Analyzes resumes against JDs and provide ATS-compliant feedback. |
| **🥗 Calorie Calculator** | Estimate calories from uploaded food images for diet tracking. |
| **▶️ Transcript Summarizer**| Generate concise summaries of YouTube video transcripts using Gemini. |

---

### 💹 3) Retrieval Augmented Generation

This part explores the concepts and projects related to Retrieval Augmented Generation (RAGs) from Udemy's [Ultimate RAG Bootcamp Using Langchain, LangGraph & Langsmith](https://www.udemy.com/course/ultimate-rag-bootcamp-using-langchainlanggraph-langsmith/) course by Krish Naik.

| <div align="center">⚡Project / 📂 Concept<img width="175" height="1"/></div> | <div align="center">💡 Description<img width="600" height="1"/></div> |
| :--- | :--- |
| **📉 Data Ingestion & Parsing** | Revision of Text Splitters, different types of loaders w.r.t the data types. <br><sub>*Tech:* <kbd>langchain_text_splitters</kbd> <kbd>Document</kbd> <kbd>document_loaders</kbd> <kbd>unstructured</kbd> </sub> |
| **🪡 Data Embeddings** | Different types of data embedding techniques revisited. <br><sub>*Tech:* <kbd>HuggingFaceEmbeddings</kbd> <kbd>OpenAIEmbeddings</kbd> <kbd>sentence_transformers</kbd> </sub>|
| **🫙 Vector Stores** | A quick overview of different vector stores to store vectors. <br><sub>*Tech:* <kbd>Chroma</kbd> <kbd>FAISS</kbd> <kbd>InMemoryVectorStore</kbd> <kbd>AstraDB</kbd> <kbd>Pinecone</kbd> </sub>|
| **🔔 Advanced Chunking** | An introduction to Semantic Chunking technique in RAG. <br><sub>*Tech:* <kbd>SemanticChunker</kbd> <kbd>FAISS</kbd> <kbd>langchain_experimental</kbd> </sub>|
| **🤗 Hybrid Search** | Review of basic hybrid search technniques. <br><sub>*Tech:* <kbd>BM25Retriever</kbd> <kbd>EnsembleRetriever</kbd> <kbd>Re-Ranking</kbd> <kbd>MMR</kbd> </sub>|
| **🎥 Query Enhancement** | Description of how to enhance user queries. <br><sub>*Tech:* <kbd>Query Enhancement</kbd> <kbd>Query Decomposition</kbd> <kbd>HypotheticalDocumentEmbedder</kbd>|
| **⚡ RAG Types** | Covers different types of RAGs available. <br><sub>*Tech:* <kbd>Multimodal RAG</kbd> <kbd>Agentic RAG</kbd> <kbd>Autonomous RAG</kbd> <kbd>Multi-Agent RAG</kbd> <kbd>Corrective RAG</kbd> <kbd>Adaptive RAG</kbd> <kbd>Memory RAG</kbd> <kbd>Cache RAG</kbd> <kbd>Vectorless RAG</kbd> |
| **📉 LangGraph** | Idea of creating stateful AI agents and multi-agent workflows. <br><sub>*Tech:* <kbd>langgraph</kbd> <kbd>StateGraph</kbd> <kbd>dataclass</kbd> <kbd>pydantic</kbd> <kbd>bind_tools</kbd> <kbd>ReAct</kbd> <kbd>MemorySaver</kbd> |
| **💂🏾 Guardrails** | Talks about different middleware techniques in detail. <br><sub>*Tech:* <kbd>PIIMiddleware</kbd> <kbd>HumanInTheLoopMiddleware</kbd> <kbd>AgentMiddleware</kbd> <kbd>AgentState</kbd> |
| **🚪 Gateways** | Covers about LLM Gateways and examples. <br><sub>*Tech:* <kbd>litellm</kbd> <kbd>ChatLiteLLM</kbd> <kbd>completion</kbd> <kbd>completion_cost</kbd> <kbd>Router</kbd> |
| **🫙 RAG Evaluation** | Discusses about evaluation of LLMs with Langsmith. <br><sub>*Tech:* <kbd>langsmith</kbd> <kbd>traceable</kbd> <kbd>Correctness</kbd> <kbd>Groundedness</kbd> |

---

### 🩼 4) Agentic AI Workflows

This sections gives an idea about the core concepts behind Agentic AI and how intelligent agents operate. It provides an overview on building autonomous, event-driven AI workflows with memory, reasoning, and tools. Resources through the Udemy's [Complete Agentic AI Bootcamp With Langgraph and Langchain](https://www.udemy.com/course/complete-agentic-ai-bootcamp-with-langgraph-and-langchain/?couponCode=MT261019G2) course by Krish Naik. 

| <div align="center">⚡Project / 📂 Concept<img width="175" height="1"/></div> | <div align="center">💡 Description<img width="600" height="1"/></div> |
| :--- | :--- |
| **🦉 Pydantic** | Gives an idea about the Pydantic data validation technique in detail. <br><sub>*Tech:* <kbd>BaseModel</kbd> <kbd>dataclass</kbd> <kbd>pydantic</kbd> </sub>|
| **⏳ Workflows** | A detailed overview of creating AI workflows using Langgraph. <br><sub>*Tech:* <kbd>Field</kbd> <kbd>StateGraph</kbd> <kbd>TypedDict</kbd> <kbd>with_structured_output</kbd> <kbd>llm_call_evaluator</kbd> </sub>|
| **👱🏾 Human in the Loop** | How to use "Human in the Loop" feature using Langgraph. <br><sub>*Tech:* <kbd>HumanMessage</kbd> <kbd>stream</kbd> <kbd>SystemMessage</kbd> <kbd>bind_tools</kbd> </sub>|
| **🤖 Basic Chatbot Project** | Implemented an Agentic Chatbot project using Langgraph and Streamlit. <br><sub>*Tech:* <kbd>streamlit</kbd> <kbd>GroqLLM</kbd> <kbd>StateGraph</kbd> <kbd>nodes</kbd> </sub>|
| **🕸️ Web Chatbot Project** | Implemented an Agentic Chatbot project with web functionaility using Langgraph. <br><sub>*Tech:* <kbd>streamlit</kbd> <kbd>GroqLLM</kbd> <kbd>StateGraph</kbd> <kbd>TavilySearchResults</kbd> </sub>|
| **⛑️ Agentic AI News Project** | Implemented an AI News Summarizer agent with langgraph. <br><sub>*Tech:* <kbd>streamlit</kbd> <kbd>GroqLLM</kbd> <kbd>StateGraph</kbd> <kbd>TavilySearchResults</kbd> <kbd>TavilyClient</kbd> </sub>|

---

### 🔌 5) Model Context Protocol

This section shows one of the best connecting mediums between a client and tools / services, with the help of Model Context Protocol, or MCP for short. The resources have been given by Udemy's [Complete MCP Bootcamp: Build Next-Gen AI Agents with MCP](https://www.udemy.com/course/complete-mcp-bootcamp-build-next-gen-ai-agents-with-mcp/?couponCode=MT261228G1) course by Krish Naik. 

| <div align="center">⚡Project / 📂 Concept<img width="175" height="1"/></div> | <div align="center">💡 Description<img width="600" height="1"/></div> |
| :--- | :--- |
| **🖥️ Claude Desktop** | [Reference:](https://github.com/modelcontextprotocol/servers?tab=readme-ov-file) To connect different MCP servers with Claude. <br><sub>*Tech:* <kbd>claude</kbd> <kbd>.mcpb files</kbd> <kbd>plugins and connectors</kbd> </sub>|
| **🫂 Create an MCP server** | Updating the Claude configuration to interact with custom MCP servers. <br><sub>*Tech:* <kbd>MCPServer</kbd> <kbd>@mcp.tool()</kbd> <kbd>subprocess</kbd> </sub>|
| **🔫 Connect an MCP server** | Connect a custom MCP server in Cursor IDE. <br><sub>*Tech:* <kbd>MCPServer</kbd> <kbd>@mcp.tool()</kbd> <kbd>subprocess</kbd> <kbd>mcp.json</kbd> </sub>|
| **🖤 LLM + MCP Client & Server** | Create an MCP Client and run an MCP server inside it. <br><sub>*Tech:* <kbd>AsyncExitStack</kbd> <kbd>google.genai</kbd> <kbd>StdioServerParameters</kbd> <kbd>stdio_client</kbd> </sub>|
| **😱 Docker with MCP** | Run an MCP Server through Docker containers. <br><sub>*Tech:* <kbd>Docker</kbd> <kbd>dockerfile</kbd> <kbd>claude</kbd> <kbd>MCP configuration</kbd> </sub>|
| **🥸 Langchain MCP Adapters** | Load the available MCP tools through Langchain adapters. <br><sub>*Tech:* <kbd>ChatGoogleGenerativeAI</kbd> <kbd>load_mcp_tools</kbd> <kbd>create_react_agent</kbd> <kbd>ClientSession</kbd> </sub>|
| **🧶 MCP Server with SSE** | When you wish to connect a remote MCP server locally. <br><sub>*Tech:* <kbd>SseServerTransport</kbd> <kbd>sse_client</kbd> <kbd>ClientSession</kbd> </sub>|
