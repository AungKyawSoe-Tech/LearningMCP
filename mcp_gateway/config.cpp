#include "config.h"
#include <fstream>
#include <nlohmann/json.hpp>
#include <thread>
#include <chrono>
#include <iostream>

bool load_config(const std::string& filename, ServerConfig& config) {
    std::ifstream f(filename);
    if (!f.is_open()) return false;
    
    nlohmann::json j;
    f >> j;
    
    config.tcp_port = j.value("tcp_port", 5000);
    config.http_port = j.value("http_port", 8080);
    config.coap_port = j.value("coap_port", 5683);
    
    // Load MCP services
    if (j.contains("services")) {
        for (auto& [key, value] : j["services"].items()) {
            MCPService service;
            service.name = key;
            service.url = value.value("url", "");
            service.enabled = value.value("enabled", true);
            service.timeout_ms = value.value("timeout_ms", 30000);
            
            if (value.contains("endpoints") && value["endpoints"].is_array()) {
                for (const auto& endpoint : value["endpoints"]) {
                    service.endpoints.push_back(endpoint);
                }
            }
            
            config.services[key] = service;
            std::cout << "Loaded MCP service: " << key << " at " << service.url << std::endl;
        }
    }
    
    return true;
}