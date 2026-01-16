# Project Context and Progress: AI Stock Trading Platform

## Vision & Goals
- Build an agentic, AI-driven stock trading platform for education and experimentation
- Integrate time series forecasting (TimesFM), LLM/SLM decision engines, and MCP servers
- Support manual and AI-powered mock trading with real market data
- Modular, agent-driven architecture for extensibility and automation

## Achievements So Far
- Project structure, personas, and milestone tracking scaffolded
- TimesFM repo cloned and Python environment set up
- Market data fetchers implemented for Alpha Vantage (working) and Finnhub (tech debt)
- Successfully downloaded and validated AAPL historical data from Alpha Vantage
- Ran TimesFM test script with valid data (simulated forecast)
- Technical debt and process documentation started (TECHDEBT.md, wikis)


## Next Steps
1. Integrate TimesFM into an MCP server (API endpoint for forecasting)
	- Build or update tfm_integration/server.py to expose a /forecast endpoint
	- Load TimesFM model and return predictions for given price series
2. Build/extend Market Data MCP for robust, multi-provider data access
	- Add endpoints for historical and real-time prices
	- Implement data validation and fallback logic
3. Design and scaffold GUI app for stock tracking, charting, and mock trading
	- Choose framework (PyQt, Electron, or web-based)
	- Start with basic features, expand iteratively
4. Implement LLM/SLM manager for AI trading and educational features
	- Design interaction with local/cloud LLMs
5. Continue documenting architecture, APIs, and process in wikis and markdown

**Immediate Focus:**
- Start with TimesFM MCP server integration (step 1 above)

## Discussed (Not Yet Planned)
- Full agentic workflow for project management and ticketing
- Distributed agent/AI persona management and coordination
- RAG (Retrieval-Augmented Generation) for LLMs
- Multi-market support (FOREX, commodities)
- Real-money trading integration (after mock trading phase)
- Advanced analytics, dashboards, and risk controls

## Technical Debt
- Finnhub API integration (currently failing)
- Unified, abstracted market data layer for redundancy/validation
- Automated test coverage for all MCP endpoints

---

This file will be updated as the project evolves. See wikis and milestone tracker for detailed progress and plans.
