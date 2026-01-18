# System Architecture

## Overview
The platform is built on modular MCP servers for:
- Time Series Forecasting (TimesFM)
- LLM Decision Engine
- Market Data
- Mock Trading

A GUI app interfaces with these servers and a local database for mock trading and analytics.

## Components
- MCP Servers: REST APIs for each service
- GUI Application: Desktop or web-based client
- Database: Local SQLite for user data
- LLM Manager: Routes requests to local/cloud LLMs

## Data Flow
1. GUI requests forecasts, market data, and trading actions via MCP servers
2. TimesFM MCP returns predictions
3. LLM MCP provides analysis and trading decisions
4. Market Data MCP supplies real-time and historical prices
5. Mock Trading MCP manages virtual portfolio and trades
