# MCP System Architecture (v4)

## Overview
This document describes the architecture of the modular AI trading platform, including all MCP servers, their interfaces, use cases, and data flow. This version reflects the explicit relationship between the User GUI and User Actions.

## Components

### 1. User GUI (PyQt5)
- **Role:** Main user interface for trading, analysis, and documentation.
- **Interfaces:**
  - Sends HTTP requests to all MCP servers.
  - Initiates all user actions.
- **Use Cases:**
  - Request forecasts
  - Query market data
  - Run LLM/SLM analysis
  - Read/write documentation
  - Export/import docs

### 2. User Actions
- **Role:** Actions initiated by the user through the GUI.
- **Examples:**
  - Request Forecast
  - Query Market Data
  - Run LLM/SLM Analysis
  - Read/Write Docs
  - Export/Import Docs
- **Relationship:**
  - All actions are initiated via the User GUI (PyQt5).

### 3. Market Data MCP (FastAPI)
- **Role:** Provides historical and real-time market data.
- **Endpoints:**
  - `/prices`, `/realtime` (GET/POST)
- **Data Flow:**
  - Fetches data from external APIs (Alpha Vantage, Finnhub)
  - Returns data to GUI

### 4. TimesFM MCP (FastAPI)
- **Role:** Time series forecasting using TimesFM model.
- **Endpoints:**
  - `/forecast` (POST)
- **Data Flow:**
  - Receives price series from GUI
  - Returns predictions

### 5. LLM/SLM Manager MCP (FastAPI)
- **Role:** Orchestrates LLM/SLM queries for trading and educational features.
- **Endpoints:**
  - `/llm_query` (POST)
  - `/providers` (GET)
- **Data Flow:**
  - Forwards requests to LLM providers (OpenAI, Ollama, Local LLM)
  - Returns results to GUI

### 6. BookStack MCP (FastAPI)
- **Role:** Documentation platform integration.
- **Endpoints:**
  - `/pages/create`, `/pages/get`, `/pages/update`, `/pages/search`, `/pages/delete/{page_id}`
  - `/books/create`, `/books/list`, `/books/get/{book_id}`
  - `/chapters/create`
  - `/export/page/{page_id}/pdf`, `/export/page/{page_id}/markdown`
- **Data Flow:**
  - Interacts with BookStack API for documentation CRUD and export

### 7. LLM Providers (OpenAI, Ollama, Local LLM)
- **Role:** Provide language model completions.
- **Interfaces:**
  - API calls from LLM/SLM Manager MCP
- **Data Flow:**
  - Receives prompts, returns completions

## Data Flow Summary
- **User GUI** initiates all user actions and sends requests to MCP servers for forecasts, market data, LLM analysis, and documentation.
- **Market Data MCP** fetches and returns market data.
- **TimesFM MCP** returns forecasts.
- **LLM/SLM Manager MCP** forwards LLM queries to providers and returns results.
- **BookStack MCP** manages documentation.
- **LLM Providers** respond to LLM/SLM Manager MCP.

## Use Case Examples
- User requests a forecast: GUI → TimesFM MCP → TimesFM model → GUI
- User queries market data: GUI → Market Data MCP → Data provider → GUI
- User runs LLM analysis: GUI → LLM/SLM Manager MCP → LLM provider → GUI
- User reads/writes docs: GUI → BookStack MCP → BookStack API → GUI

## Diagram Reference
- See MCP_Architecture_v4.svg for a visual representation.

---
**Version:** 4
**Date:** January 18, 2026
