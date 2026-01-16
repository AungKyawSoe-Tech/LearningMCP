# TimesFM MCP Server Integration

This folder contains the MCP server implementation for integrating TimesFM time series forecasting into your agentic trading system.

## Structure
- `server.py`: Main MCP server (Flask/FastAPI) exposing TimesFM tools
- `tools/`: Individual tool implementations (forecast, batch_forecast, backtest, etc.)
- `models/`: Model loading and management
- `data/`: Example input data and test files
- `requirements.txt`: Python dependencies

## Example Tools
- `/forecast`: Accepts historical price data, returns TimesFM predictions
- `/batch_forecast`: Forecasts multiple assets in one request
- `/backtest`: Compares TimesFM predictions to actuals
- `/get_model_info`: Returns model status and configuration

## Getting Started
1. Install dependencies: `pip install -r requirements.txt`
2. Run the server: `python server.py`
3. Send requests to the endpoints as documented

## Notes
- TimesFM model loads at server startup for fast inference
- Input/output formats are JSON for easy integration
- Extend tools as needed for your trading workflow
