# API Specifications

## TimesFM MCP
- `/forecast`: POST, input: price series, output: forecast
- `/batch_forecast`: POST, input: multiple series, output: forecasts
- `/get_model_info`: GET, output: model status

## LLM MCP
- `/analyze`: POST, input: market data, output: analysis/suggestions
- `/trade_decision`: POST, input: forecasts, output: trade action

## Market Data MCP
- `/get_price`: GET, input: ticker, output: current price
- `/get_history`: GET, input: ticker/date range, output: historical prices

## Mock Trading MCP
- `/deposit`: POST, input: amount, output: new balance
- `/trade`: POST, input: buy/sell, ticker, quantity, output: trade result
- `/portfolio`: GET, output: current holdings
