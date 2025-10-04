#pragma once
#include <string>
#include <curl/curl.h>
#include <nlohmann/json.hpp>

void start_http_server(int port, const std::string& openai_api_key);
std::string rag_query(const std::string& query, const std::string& openai_api_key);
#include "http_server.h"

using json = nlohmann::json;

// Helper that talks to your RAG service (e.g., a local FastAPI or a vector‑store endpoint)
std::string rag_query(const std::string& query, const std::string& openai_api_key) {
    CURL* curl = curl_easy_init();
    if (!curl) return "curl init failed";

    struct curl_slist* headers = nullptr;
    headers = curl_slist_append(headers, ("Authorization: Bearer " + openai_api_key).c_str());
    headers = curl_slist_append(headers, "Content-Type: application/json");

    json payload;
    payload["question"] = query;
    std::string payload_str = payload.dump();

    curl_easy_setopt(curl, CURLOPT_URL, "http://localhost:9000/rag");   // RAG endpoint
    curl_easy_setopt(curl, CURLOPT_HTTPHEADER, headers);
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, payload_str.c_str());

    std::string response;
    curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION,
        [](char* ptr, size_t size, size_t nmemb, void* userdata) -> size_t {
            std::string* out = static_cast<std::string*>(userdata);
            out->append(ptr, size * nmemb);
            return size * nmemb;
        });
    curl_easy_setopt(curl, CURLOPT_WRITEDATA, &response);

    CURLcode res = curl_easy_perform(curl);
    if (res != CURLE_OK) {
        response = std::string("curl error: ") + curl_easy_strerror(res);
    }

    curl_slist_free_all(headers);
    curl_easy_cleanup(curl);
    return response;
}void start_http_server(int port, const std::string& openai_api_key) {
    httplib::Server svr;

    svr.Post("/query", [&](const httplib::Request& req, httplib::Response& res) {
        json body = json::parse(req.body);
        std::string question = body["question"];
        std::string answer = rag_query(question, openai_api_key);
        res.set_content(answer, "application/json");
    });

    svr.listen("0.0.0.0", port);
}{
  "name": "mcp-rag",
  "displayName": "MCP RAG",
  "description": "Send a query to the MCP server and get a RAG answer",
  "version": "0.0.1",
  "engines": { "vscode": "^1.80.0" },
  "activationEvents": ["onCommand:mcp.sendQuery"],
  "main": "./out/extension.js",
  "contributes": {
    "commands": [
      {
        "command": "mcp.sendQuery",
        "title": "Send Query to MCP RAG"
      }
    ]
  },
  "scripts": {
    "vscode:prepublish": "npm run compile",
    "compile": "tsc -p ./"
  },
  "devDependencies": {
    "@types/vscode": "^1.80.0",
    "typescript": "^5.0.0"
  }
}import * as vscode from 'vscode';
import fetch from 'node-fetch';

export function activate(context: vscode.ExtensionContext) {
    let disposable = vscode.commands.registerCommand('mcp.sendQuery', async () => {
        const editor = vscode.window.activeTextEditor;
        if (!editor) {
            vscode.window.showErrorMessage('No active editor');
            return;
        }

        const selection = editor.selection;
        const query = editor.document.getText(selection) || editor.document.getText();

        try {
            const resp = await fetch('http://localhost:8080/query', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ question: query })
            });
            const text = await resp.text();
            vscode.window.showInformationMessage(`RAG answer: ${text}`);
        } catch (e) {
            vscode.window.showErrorMessage(`Failed to query MCP: ${e}`);
        }
    });

    context.subscriptions.push(disposable);
}

export function deactivate() {}import * as vscode from 'vscode';
import fetch from 'node-fetch';

export function activate(context: vscode.ExtensionContext) {
    let disposable = vscode.commands.registerCommand('mcp.sendQuery', async () => {
        const editor = vscode.window.activeTextEditor;
        if (!editor) {
            vscode.window.showErrorMessage('No active editor');
            return;
        }

        const selection = editor.selection;
        const query = editor.document.getText(selection) || editor.document.getText();

        try {
            const resp = await fetch('http://localhost:8080/query', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ question: query })
            });
            const text = await resp.text();
            vscode.window.showInformationMessage(`RAG answer: ${text}`);
        } catch (e) {
            vscode.window.showErrorMessage(`Failed to query MCP: ${e}`);
        }
    });

    context.subscriptions.push(disposable);
}

export function deactivate() {}cd mcp-vscode-extension
npm install
npm run compile
code --install-extension .{
  "name": "mcp-rag",
  "displayName": "MCP RAG",
  "description": "Send a query to the MCP server and get a RAG answer",
  "version": "0.0.1",
  "engines": { "vscode": "^1.80.0" },
  "activationEvents": ["onCommand:mcp.sendQuery"],
  "main": "./out/extension.js",
  "contributes": {
    "commands": [
      {
        "command": "mcp.sendQuery",
        "title": "Send Query to MCP RAG"
      }
    ]
  },
  "scripts": {
    "vscode:prepublish": "npm run compile",
    "compile": "tsc -p ./"
  },
  "devDependencies": {
    "@types/vscode": "^1.80.0",
    "typescript": "^5.0.0"
  }
}void start_http_server(int port, const std::string& openai_api_key) {
    httplib::Server svr;

    svr.Post("/query", [&](const httplib::Request& req, httplib::Response& res) {
        json body = json::parse(req.body);
        std::string question = body["question"];
        std::string answer = rag_query(question, openai_api_key);
        res.set_content(answer, "application/json");
    });

    svr.listen("0.0.0.0", port);
}#include "config.h"
#include "tcp_server.h"
#include "http_server.h"
#include "coap_server.h"
#include <iostream>
#include <thread>
#include <chrono>
#include <fstream>
#include <string>

int main() {
    ServerConfig config;
    if (!load_config("config.json", config)) {
        std::cerr << "Failed to load config.json" << std::endl;
        return 1;
    }
    start_tcp_server(config.tcp_port);

    std::string openai_api_key;
    std::ifstream keyfile("openai_api_key.txt");
    if (keyfile) std::getline(keyfile, openai_api_key);

    // Pass the key to your HTTP server
    start_http_server(8080, openai_api_key);
    start_coap_server(config.coap_port);

    std::cout << "MCP server running. Press Ctrl+C to exit." << std::endl;
    while (true) {
        std::this_thread::sleep_for(std::chrono::seconds(60));
    }
    return 0;
}