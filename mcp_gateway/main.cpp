#include "config.h"
#include "tcp_server.h"
#include "http_server.h"
#include "coap_server.h"
#include "httplib.h"
#include <iostream>
#include <thread>
#include <chrono>
#include <string>
#include <curl/curl.h>
#include <nlohmann/json.hpp>

using json = nlohmann::json;

// Generic function to forward requests to MCP services
std::string forward_to_service(const std::string& service_url, const std::string& payload, int timeout_ms = 30000) {
    CURL* curl = curl_easy_init();
    if (!curl) {
        json error;
        error["error"] = "Failed to initialize curl";
        return error.dump();
    }

    struct curl_slist* headers = nullptr;
    headers = curl_slist_append(headers, "Content-Type: application/json");

    curl_easy_setopt(curl, CURLOPT_URL, service_url.c_str());
    curl_easy_setopt(curl, CURLOPT_HTTPHEADER, headers);
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, payload.c_str());
    curl_easy_setopt(curl, CURLOPT_TIMEOUT_MS, timeout_ms);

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
        json error;
        error["error"] = std::string("Request failed: ") + curl_easy_strerror(res);
        response = error.dump();
    }

    curl_slist_free_all(headers);
    curl_easy_cleanup(curl);
    return response;
}

// Health check for a service
bool check_service_health(const std::string& base_url) {
    CURL* curl = curl_easy_init();
    if (!curl) return false;

    std::string health_url = base_url + "/";
    curl_easy_setopt(curl, CURLOPT_URL, health_url.c_str());
    curl_easy_setopt(curl, CURLOPT_TIMEOUT_MS, 5000);
    curl_easy_setopt(curl, CURLOPT_NOBODY, 1L);

    CURLcode res = curl_easy_perform(curl);
    long response_code = 0;
    curl_easy_getinfo(curl, CURLINFO_RESPONSE_CODE, &response_code);
    curl_easy_cleanup(curl);

    return (res == CURLE_OK && response_code == 200);
}

void start_http_server(int port, const ServerConfig& config) {
    httplib::Server svr;

    // Health check endpoint
    svr.Get("/health", [&](const httplib::Request& req, httplib::Response& res) {
        json health;
        health["status"] = "healthy";
        health["services"] = json::object();
        
        for (const auto& [name, service] : config.services) {
            if (service.enabled) {
                bool is_healthy = check_service_health(service.url);
                health["services"][name] = {
                    {"url", service.url},
                    {"status", is_healthy ? "up" : "down"}
                };
            }
        }
        
        res.set_content(health.dump(2), "application/json");
    });

    // PDF MCP endpoints
    svr.Post("/mcp/pdf/upload", [&](const httplib::Request& req, httplib::Response& res) {
        auto it = config.services.find("pdf");
        if (it == config.services.end() || !it->second.enabled) {
            json error;
            error["error"] = "PDF service not configured";
            res.status = 503;
            res.set_content(error.dump(), "application/json");
            return;
        }
        
        std::string service_url = it->second.url + "/pdf/upload";
        std::string response = forward_to_service(service_url, req.body, it->second.timeout_ms);
        res.set_content(response, "application/json");
    });

    svr.Post("/mcp/pdf/url", [&](const httplib::Request& req, httplib::Response& res) {
        auto it = config.services.find("pdf");
        if (it == config.services.end() || !it->second.enabled) {
            json error;
            error["error"] = "PDF service not configured";
            res.status = 503;
            res.set_content(error.dump(), "application/json");
            return;
        }
        
        std::string service_url = it->second.url + "/pdf/url";
        std::string response = forward_to_service(service_url, req.body, it->second.timeout_ms);
        res.set_content(response, "application/json");
    });

    svr.Post("/mcp/pdf/batch", [&](const httplib::Request& req, httplib::Response& res) {
        auto it = config.services.find("pdf");
        if (it == config.services.end() || !it->second.enabled) {
            json error;
            error["error"] = "PDF service not configured";
            res.status = 503;
            res.set_content(error.dump(), "application/json");
            return;
        }
        
        std::string service_url = it->second.url + "/pdf/batch";
        std::string response = forward_to_service(service_url, req.body, it->second.timeout_ms * 3);
        res.set_content(response, "application/json");
    });

    // Plane MCP endpoints (ready for when implemented)
    svr.Post("/mcp/plane/issues/list", [&](const httplib::Request& req, httplib::Response& res) {
        auto it = config.services.find("plane");
        if (it == config.services.end() || !it->second.enabled) {
            json error;
            error["error"] = "Plane service not configured or not enabled";
            res.status = 503;
            res.set_content(error.dump(), "application/json");
            return;
        }
        
        std::string service_url = it->second.url + "/issues/list";
        std::string response = forward_to_service(service_url, req.body, it->second.timeout_ms);
        res.set_content(response, "application/json");
    });

    svr.Post("/mcp/plane/issues/create", [&](const httplib::Request& req, httplib::Response& res) {
        auto it = config.services.find("plane");
        if (it == config.services.end() || !it->second.enabled) {
            json error;
            error["error"] = "Plane service not configured or not enabled";
            res.status = 503;
            res.set_content(error.dump(), "application/json");
            return;
        }
        
        std::string service_url = it->second.url + "/issues/create";
        std::string response = forward_to_service(service_url, req.body, it->second.timeout_ms);
        res.set_content(response, "application/json");
    });

    // BookStack MCP endpoints (ready for when implemented)
    svr.Post("/mcp/bookstack/pages/create", [&](const httplib::Request& req, httplib::Response& res) {
        auto it = config.services.find("bookstack");
        if (it == config.services.end() || !it->second.enabled) {
            json error;
            error["error"] = "BookStack service not configured or not enabled";
            res.status = 503;
            res.set_content(error.dump(), "application/json");
            return;
        }
        
        std::string service_url = it->second.url + "/pages/create";
        std::string response = forward_to_service(service_url, req.body, it->second.timeout_ms);
        res.set_content(response, "application/json");
    });

    svr.Post("/mcp/bookstack/pages/get", [&](const httplib::Request& req, httplib::Response& res) {
        auto it = config.services.find("bookstack");
        if (it == config.services.end() || !it->second.enabled) {
            json error;
            error["error"] = "BookStack service not configured or not enabled";
            res.status = 503;
            res.set_content(error.dump(), "application/json");
            return;
        }
        
        std::string service_url = it->second.url + "/pages/get";
        std::string response = forward_to_service(service_url, req.body, it->second.timeout_ms);
        res.set_content(response, "application/json");
    });

    std::cout << "MCP Gateway listening on port " << port << std::endl;
    svr.listen("0.0.0.0", port);
}

int main() {
    std::cout << "Starting MCP Gateway..." << std::endl;
    
    ServerConfig config;
    if (!load_config("config.json", config)) {
        std::cerr << "Failed to load config.json" << std::endl;
        return 1;
    }
    
    std::cout << "Configuration loaded successfully" << std::endl;
    std::cout << "TCP Port: " << config.tcp_port << std::endl;
    std::cout << "HTTP Port: " << config.http_port << std::endl;
    std::cout << "CoAP Port: " << config.coap_port << std::endl;
    std::cout << "Loaded " << config.services.size() << " MCP services" << std::endl;
    
    // Start servers in separate threads
    std::thread tcp_thread([&]() {
        start_tcp_server(config.tcp_port);
    });
    
    std::thread coap_thread([&]() {
        start_coap_server(config.coap_port);
    });
    
    // HTTP server runs on main thread
    start_http_server(config.http_port, config);
    
    tcp_thread.join();
    coap_thread.join();
    
    return 0;
}