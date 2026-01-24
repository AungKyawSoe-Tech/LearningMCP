# Mock Trading App UI and Data Flow (last_context.md)

## UI Layout (Top to Bottom)

1. **Symbol Selector (ComboBox)**
   - User selects a stock symbol (e.g., AAPL, MSFT, etc.)

2. **Chart Area (matplotlib)**
   - Displays price history for the selected symbol.
   - Right-clicking on the chart can open a trade dialog for that date/price.

3. **Manual Trade Controls (GroupBox)**
   - **Symbol:** Auto-filled from the symbol selector.
   - **Quantity:** User input.
   - **Price:** Auto-filled with the latest (today's) price for the selected symbol.
   - **Buy/Sell Buttons:** Execute trades at the specified quantity and price.

4. **Portfolio Table (GroupBox)**
   - Shows current holdings: symbol and quantity.

5. **Bank Actions (GroupBox)**
   - **Cash Balance:** Shows available cash.
   - **Bank Balance:** Shows available bank funds.
   - **Top Up/Withdraw Controls:** User can move funds between bank and cash.

6. **Trade Log Table (GroupBox)**
   - Shows trade history: time, action, symbol, quantity, price, and status.

---

## Data Flow

- When a symbol is selected, the price field in trade controls is auto-filled with the latest price for that symbol.
- All tables and balances update after each trade or bank action.
- Chart updates to reflect the selected symbol's price history.
- Clicking on the chart can pre-fill the trade dialog with the clicked price/date.

---

## Planned Improvements

- Ensure the price field always shows the current/latest price for the selected symbol.
- Keep the UI responsive and update all relevant fields after any user action.

---

*This document captures the intended UI and data flow for the single-user mock trading app as of the latest context.*
