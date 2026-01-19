# MCP Architecture v5 (2026-01-19)

## Overview
This document describes the updated architecture and workflow for the agentic trading platform, including dual mock trading agents (TimesFM and RAG), RL trainer, and third-party data integration. The design supports direct comparison and continuous learning.

## Architecture Diagram
![MCP Architecture v5](MCP_Architecture_v5.svg)

## Components
- **User GUI (PyQt5):** Main interface for user actions, agent selection, and results visualization.
- **TimesFM Agent:** Uses TimesFM MCP for forecasts.
- **RAG Agent:** Uses RAG MCP for forecasts augmented with external/contextual data.
- **Comparison &amp; Analysis:** Collects outputs from both agents for side-by-side evaluation and metrics.
- **Market Data MCP:** Provides real-time and historical market data.
- **TimesFM MCP:** Time series forecasting service.
- **RAG MCP:** Retrieval-augmented forecasting service.
- **BookStack MCP:** Knowledge/context management.
- **OpenAI/Ollama/Local LLM:** LLM/SLM integration for advanced context and reasoning.

## Data Flow &amp; Learning Loops
- User selects agent(s) and initiates mock trading.
- Both agents receive identical market data and user actions.
- TimesFM Agent uses TimesFM MCP; RAG Agent uses RAG MCP (with BookStack, PDF, third-party data).
- Comparison &amp; Analysis module collects forecasts, signals, and metrics for evaluation.
- RL Trainer MCP can update agent policies based on trading outcomes and user feedback.

## Mock Trading Workflow Diagram
![Mock Trading Comparison Workflow](MCP_MockTrading_Comparison_v1.svg)

## Workflow Steps
1. **Select Agent(s):** User chooses TimesFM, RAG, or both for mock trading.
2. **Input/Load Data:** User provides or loads market data for simulation.
3. **Start Mock Trading:** Agents generate forecasts and trading signals.
4. **Trade Execution:** Simulated trades are executed in virtual portfolios.
5. **Collect Results:** System gathers trade logs and performance metrics.
6. **Compare Metrics:** Side-by-side comparison of agent performance (returns, Sharpe ratio, win rate, etc.).
7. **Visualize &amp; Export:** Results are visualized and can be exported for further analysis.

## Change Log
- v5 (2026-01-19): Updated architecture and workflow diagrams, clarified agent interaction, added RL and third-party data blocks.
