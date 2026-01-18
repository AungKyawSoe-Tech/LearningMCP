# MCP Server (Model Context Protocol)

This repository provides a minimal C++ MCP (Model Context Protocol) server that:
- Serves TCP, HTTP and CoAP endpoints
- Acts as a bridge to an LLM / RAG backend (HTTP-based)
- Includes a small VS Code extension (mcp-vscode-extension) to send queries from the editor
- CI builds with CMake and produces a Debian package (versioned via `VERSION`)

Quick highlights
- HTTP endpoints:
  - POST /query  -> forwards a JSON { "question": "<text>" } to the configured RAG endpoint and returns JSON
  - POST /llm    -> (optional) forwards a prompt to an LLM API (OpenAI)
- RAG backend assumed to run locally at http://localhost:9000/rag (configurable in code)
- OpenAI API key (if used) is read from `openai_api_key.txt` in repo root (do NOT commit secrets)

Example config.json
# What is MCP (Model Context Protocol)

"MCP stands for Model Context Protocol, an open standard introduced by Anthropic in November 2024.

Its purpose is to improve how AI models interact with external systems, not by modifying the models themselves, but by providing them structured, secure access to real-world data, tools, and services.

An MCP server is a standalone service that exposes specific capabilities such as reading files, querying databases, invoking APIs, or offering reusable prompts, in a standardized format that AI models can understand.

Rather than building custom integrations for every individual data source or tool, developers can implement MCP servers that conform to a shared protocol.

This eliminates the need for repetitive boilerplate and reduces complexity in AI applications." [Reference: https://itsfoss.com/mcp-servers/]

See USB-C example of how MCP servers work from Norash Sarkal's blog

[Reference: https://norahsakal.com/blog/mcp-vs-api-model-context-protocol-explained/]

See image below from Norah Sakal's Blog:

<img src="USB-C-Example-MCP-Servers.png" alt="USB-C-Example-MCP-Servers image">

## MCP Server Template

A minimal C++ MCP (**Model Context Protocol**) server supporting:
- Raw TCP socket (custom protocol)
- HTTP (for browser/web clients, including LLM relay)
- CoAP (UDP, for IoT/embedded)

## LLM Integration

The HTTP server exposes a `/llm` endpoint.  
Send a POST request with a JSON body containing a `prompt` field.  
The server will forward the prompt to OpenAI's GPT API and return the response.

**Example:**
```sh
curl -X POST http://localhost:8080/llm -H "Content-Type: application/json" -d '{"prompt":"What is the capital of France?"}'
```

**Response:**
```json
{"response":"The capital of France is Paris."}
```

**Note:**  
You must provide your OpenAI API key in a file named `openai_api_key.txt` in the project root.

## Configuration

Edit `config.json` to set ports:
```json
{
  "tcp_port": 5000,
  "http_port": 8080,
  "coap_port": 5683,
  "rag_endpoint": "http://localhost:9000/rag"
}
```

Local development: RAG FastAPI server (for end-to-end testing)
1. Start the local RAG test server:
   ```
   cd rag_server
   python -m pip install -r requirements.txt
  ./run.sh
   ```
   The test RAG server will listen on http://0.0.0.0:9000 and accept POST /rag with JSON `{ "question": "<text>" }`.

2. Build and run MCP server:
   - Ensure `openai_api_key.txt` exists if your code calls OpenAI (can be empty for RAG tests).
   - Ensure `src/httplib.h` exists (CI can fetch/commit it automatically; see below).
   ```
   mkdir -p src
   wget -q https://raw.githubusercontent.com/yhirose/cpp-httplib/master/httplib.h -O src/httplib.h || true
   cmake -B build -S . -DCMAKE_BUILD_TYPE=Release
   cmake --build build --config Release -j$(nproc)
   ./build/mcp_server
   ```

3. Test end-to-end:
   ```
  curl -X POST http://localhost:8080/query -H "Content-Type: application/json" \
    -d '{"question":"What is the capital of France?"}'
   ```
   The MCP server will forward the question to the local RAG server and return the RAG response.

Docker-based E2E test (recommended for CI or local reproducible tests)
1. Build the rag_server docker image and start it with docker-compose:
  ```sh
  cd tests
  docker-compose up -d --build
  ```

2. Build and run the C++ server (from repo root):
  ```sh
  cmake -B build -S . -DCMAKE_BUILD_TYPE=Release
  cmake --build build --config Release -j$(nproc)
  ./build/mcp_server
  ```

3. Run the docker-based E2E test script (it will call the running server):
  ```sh
  ./tests/e2e_docker_test.sh ./build/mcp_server
  ```

4. To tear down the dockerized RAG server:
  ```sh
  cd tests
  docker-compose down
  ```

CI: automatic fetch+commit of src/httplib.h
- A workflow (`.github/workflows/fetch_httplib.yml`) will ensure `src/httplib.h` is present. If it's missing, the workflow fetches the header and commits it to the repo (uses the GITHUB_TOKEN).

Debian packaging & versioning
- Put a semantic version string in `VERSION` (e.g. `1.0.0`).
- CI builds .deb using that VERSION and creates `mcp-server_${VERSION}_amd64.deb`.

Security notes
- Do not commit `openai_api_key.txt`. Use GitHub Secrets for production CI deployments.

For more details see the repo files and the `.github/workflows` directory.