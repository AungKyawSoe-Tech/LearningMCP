#pragma once
#include <string>
#include <vector>
#include <map>

struct MCPService {
    std::string name;
    std::string url;
    std::vector<std::string> endpoints;
    bool enabled;
    int timeout_ms;
};

struct ServerConfig {
    int tcp_port;
    int http_port;
    int coap_port;
    std::map<std::string, MCPService> services;
};

bool load_config(const std::string& filename, ServerConfig& config);