# Technical Debt: Market Data Fetching

## Finnhub API Issues
- Finnhub API integration is not working (returns error: None)
- Possible causes: API key, account status, or symbol issues
- Currently using Alpha Vantage as the working data source
- Need to revisit Finnhub integration for redundancy and data validation

## Next Steps
- Proceed with TimesFM testing using Alpha Vantage data (AAPL_alphavantage.csv)
- Revisit Finnhub integration after core features are working
