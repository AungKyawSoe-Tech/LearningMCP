import sys

from PyQt5.QtWidgets import QApplication, QMainWindow, QListWidget, QVBoxLayout, QWidget, QPushButton, QLabel, QHBoxLayout
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import requests
import pandas as pd
import numpy as np

class StockChartApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('AI Stock Trading - Chart Viewer')
        self.setGeometry(100, 100, 1100, 700)
        self.symbols = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META']
        self.currency = 'USD'
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        top_layout = QHBoxLayout()
        self.symbol_list = QListWidget()
        self.symbol_list.addItems(self.symbols)
        self.symbol_list.setSelectionMode(self.symbol_list.MultiSelection)
        self.symbol_list.itemSelectionChanged.connect(self.update_chart)
        self.currency_btn = QPushButton('Toggle Currency (USD/AUD)')
        self.currency_btn.clicked.connect(self.toggle_currency)
        top_layout.addWidget(QLabel('Select Symbols:'))
        top_layout.addWidget(self.symbol_list)
        top_layout.addWidget(self.currency_btn)
        layout.addLayout(top_layout)
        self.canvas = FigureCanvas(Figure(figsize=(10, 5)))
        layout.addWidget(self.canvas)
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)
        self.update_chart()

    def toggle_currency(self):
        self.currency = 'AUD' if self.currency == 'USD' else 'USD'
        self.update_chart()

    def update_chart(self):
        selected_items = self.symbol_list.selectedItems()
        if not selected_items:
            self.canvas.figure.clear()
            self.canvas.draw()
            return
        ax = self.canvas.figure.subplots()
        ax.clear()
        today = pd.Timestamp.today().strftime('%Y-%m-%d')
        today_dt = pd.to_datetime(today)
        all_data = []
        plotted = False
        for item in selected_items:
            symbol = item.text()
            df = self.fetch_history(symbol)
            if df is None or df.empty:
                continue
            # Robustly check for required columns
            if 'timestamp' not in df.columns or 'close' not in df.columns:
                print(f"Warning: Data for {symbol} missing 'timestamp' or 'close' columns. Columns: {df.columns.tolist()}")
                print(f"First few rows for {symbol}:\n{df.head()}\n")
                # Print the raw data received from the API for further diagnosis
                raw = self.fetch_history_raw(symbol)
                print(f"Raw API data for {symbol}: {raw}\n")
                continue

    def fetch_history_raw(self, symbol):
        try:
            url = f'http://localhost:8001/get_history?symbol={symbol}&provider=alphavantage&days=60'
            resp = requests.get(url)
            if resp.status_code != 200:
                return None
            return resp.text
        except Exception as e:
            return f"Exception: {e}"
            # Ensure timestamp is datetime and sorted
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            df = df.sort_values('timestamp')
            # Save raw data for export
            df_export = df.copy()
            df_export['symbol'] = symbol
            df_export['currency'] = self.currency
            all_data.append(df_export)
            # Convert currency if needed (dummy conversion for now)
            if self.currency == 'AUD':
                df['close'] = df['close'] * 1.5  # Placeholder conversion rate
            # Plot history as line
            if not df['timestamp'].empty and not df['close'].empty:
                ax.plot(df['timestamp'], df['close'], label=f'{symbol} History', linewidth=2)
                plotted = True
            # Overlay forecast (dummy, extend last value)
            forecast = self.fetch_forecast(symbol, df['close'].values[-30:])
            if forecast is not None:
                forecast_dates = self.generate_future_dates(df['timestamp'].iloc[-1], len(forecast))
                forecast_dates_dt = pd.to_datetime(forecast_dates)
                ax.plot(forecast_dates_dt, forecast, '--', label=f'{symbol} Forecast', linewidth=2)
                plotted = True
            # Mark today (always show, even if not in data)
            ax.axvline(x=today_dt, color='red', linestyle='--', label='Today')
        # Export all data to CSV for debugging (use absolute path)
        if all_data:
            export_df = pd.concat(all_data, ignore_index=True)
            import os
            export_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'gui_app_data_export.csv'))
            export_df.to_csv(export_path, index=False)
        ax.set_xlabel('Time')
        ax.set_ylabel(f'Price ({self.currency})')
        ax.set_title('Stock Price History & Forecast')
        if plotted:
            ax.legend()
        self.canvas.draw()

    def fetch_history(self, symbol):
        try:
            url = f'http://localhost:8001/get_history?symbol={symbol}&provider=alphavantage&days=60'
            resp = requests.get(url)
            if resp.status_code != 200:
                return None
            data = resp.json()['data']
            df = pd.DataFrame(data)
            return df
        except Exception:
            return None

    def fetch_forecast(self, symbol, series):
        try:
            url = 'http://localhost:8000/forecast'
            payload = {'series': list(map(float, series)), 'horizon': 10}
            resp = requests.post(url, json=payload)
            if resp.status_code != 200:
                return None
            return resp.json()['point_forecast']
        except Exception:
            # Dummy forecast: extend last value
            return [series[-1]] * 10

    def generate_future_dates(self, last_date, horizon):
        last = pd.to_datetime(last_date)
        return [(last + pd.Timedelta(days=i+1)).strftime('%Y-%m-%d') for i in range(horizon)]

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = StockChartApp()
    window.show()
    sys.exit(app.exec_())
