
# --- New PyQt5 Mock Trading App ---
import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit,
    QTableWidget, QTableWidgetItem, QMessageBox, QGroupBox, QHeaderView, QDialog, QFormLayout, QDialogButtonBox, QComboBox
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np
import pandas as pd
from PyQt5.QtCore import Qt
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'mock_trading')))
from mock_trading.trade_execution import TradeExecution

class MockTradingApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Mock Trading App - Single User')
        self.setGeometry(100, 100, 800, 600)
        self.trade_exec = TradeExecution(initial_cash=10000.0, initial_bank=10000.0, buy_fee=0.05, sell_fee=0.02)
        self.symbols = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META']
        self.price_data = self.generate_mock_data()
        self.init_ui()

    def generate_mock_data(self):
        np.random.seed(42)
        base_prices = {'AAPL': 180, 'MSFT': 350, 'GOOGL': 400, 'AMZN': 140, 'META': 320}
        data = {}
        for sym, base in base_prices.items():
            days = pd.date_range(end=pd.Timestamp.today(), periods=60)
            prices = base + np.cumsum(np.random.randn(60))
            data[sym] = pd.DataFrame({'date': days, 'price': prices})
        return data

    def plot_chart(self):
        symbol = self.symbol_combo.currentText()
        df = self.price_data[symbol]
        ax = self.canvas.figure.subplots()
        ax.clear()
        ax.plot(df['date'], df['price'], label=symbol)
        ax.set_title(f'{symbol} Price History')
        ax.set_xlabel('Date')
        ax.set_ylabel('Price ($)')
        ax.legend()
        self.canvas.draw()

    def on_chart_click(self, event):
        if event.button == 3 and event.inaxes:
            symbol = self.symbol_combo.currentText()
            df = self.price_data[symbol]
            xdata = df['date']
            ydata = df['price']
            if event.xdata is not None:
                idx = np.argmin(np.abs([event.xdata - ax_date.timestamp()/(24*3600) for ax_date in xdata]))
                date = xdata.iloc[idx]
                price = ydata.iloc[idx]
                self.open_trade_dialog(symbol, date, price)

    def open_trade_dialog(self, symbol, date, price):
        dialog = QDialog(self)
        dialog.setWindowTitle(f'Trade {symbol} on {date.strftime("%Y-%m-%d")}')
        layout = QFormLayout(dialog)
        layout.addRow('Symbol:', QLabel(symbol))
        layout.addRow('Date:', QLabel(date.strftime('%Y-%m-%d')))
        layout.addRow('Price:', QLabel(f'{price:.2f}'))
        qty_input = QLineEdit()
        qty_input.setPlaceholderText('Quantity')
        action_combo = QComboBox()
        action_combo.addItems(['Buy', 'Sell'])
        layout.addRow('Action:', action_combo)
        layout.addRow('Quantity:', qty_input)
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        layout.addRow(buttons)
        def on_accept():
            try:
                qty = int(qty_input.text())
            except ValueError:
                QMessageBox.warning(dialog, 'Input Error', 'Quantity must be integer.')
                return
            order = {
                'symbol': symbol,
                'action': action_combo.currentText().lower(),
                'quantity': qty,
                'price': float(price)
            }
            self.trade_exec.execute_order(order)
            self.refresh()
            dialog.accept()
        buttons.accepted.connect(on_accept)
        buttons.rejected.connect(dialog.reject)
        dialog.exec_()

    def init_ui(self):
        main_layout = QVBoxLayout()

        # Symbol selector
        symbol_layout = QHBoxLayout()
        symbol_layout.addWidget(QLabel('Symbol:'))
        self.symbol_combo = QComboBox()
        self.symbol_combo.addItems(self.symbols)
        self.symbol_combo.currentIndexChanged.connect(self.plot_chart)
        symbol_layout.addWidget(self.symbol_combo)
        main_layout.addLayout(symbol_layout)

        # Chart
        self.canvas = FigureCanvas(Figure(figsize=(5, 2)))
        self.canvas.mpl_connect('button_press_event', self.on_chart_click)
        main_layout.addWidget(self.canvas)
        self.plot_chart()

        # Trade controls
        trade_box = QGroupBox('Manual Trade')
        trade_layout = QHBoxLayout()
        self.symbol_input = QLineEdit()
        self.symbol_input.setPlaceholderText('Symbol')
        self.qty_input = QLineEdit()
        self.qty_input.setPlaceholderText('Quantity')
        self.price_input = QLineEdit()
        self.price_input.setPlaceholderText('Price')
        self.buy_btn = QPushButton('Buy')
        self.buy_btn.clicked.connect(self.buy_stock)
        self.sell_btn = QPushButton('Sell')
        self.sell_btn.clicked.connect(self.sell_stock)
        trade_layout.addWidget(QLabel('Symbol:'))
        trade_layout.addWidget(self.symbol_input)
        trade_layout.addWidget(QLabel('Qty:'))
        trade_layout.addWidget(self.qty_input)
        trade_layout.addWidget(QLabel('Price:'))
        trade_layout.addWidget(self.price_input)
        trade_layout.addWidget(self.buy_btn)
        trade_layout.addWidget(self.sell_btn)
        trade_box.setLayout(trade_layout)
        main_layout.addWidget(trade_box)

        # Portfolio
        port_box = QGroupBox('Portfolio')
        port_layout = QVBoxLayout()
        self.port_table = QTableWidget(0, 2)
        self.port_table.setHorizontalHeaderLabels(['Symbol', 'Quantity'])
        self.port_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        port_layout.addWidget(self.port_table)
        port_box.setLayout(port_layout)
        main_layout.addWidget(port_box)

        # Bank actions
        bank_box = QGroupBox('Bank')
        bank_layout = QHBoxLayout()
        self.balance_label = QLabel('Cash Balance: $0.00')
        self.bank_label = QLabel('Bank Balance: $0.00')
        self.topup_input = QLineEdit()
        self.topup_input.setPlaceholderText('Amount')
        self.topup_btn = QPushButton('Top Up')
        self.topup_btn.clicked.connect(self.top_up)
        self.withdraw_btn = QPushButton('Withdraw')
        self.withdraw_btn.clicked.connect(self.withdraw)
        bank_layout.addWidget(self.balance_label)
        bank_layout.addWidget(self.bank_label)
        bank_layout.addWidget(QLabel('Amount:'))
        bank_layout.addWidget(self.topup_input)
        bank_layout.addWidget(self.topup_btn)
        bank_layout.addWidget(self.withdraw_btn)
        bank_box.setLayout(bank_layout)
        main_layout.addWidget(bank_box)

        # Trade log
        log_box = QGroupBox('Trade Log')
        log_layout = QVBoxLayout()
        self.log_table = QTableWidget(0, 6)
        self.log_table.setHorizontalHeaderLabels(['Time', 'Action', 'Symbol', 'Qty', 'Price', 'Status'])
        self.log_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        log_layout.addWidget(self.log_table)
        log_box.setLayout(log_layout)
        main_layout.addWidget(log_box)

        # Set up central widget
        widget = QWidget()
        widget.setLayout(main_layout)
        self.setCentralWidget(widget)
        self.refresh()

    def refresh(self):
        # Update balances
        port = self.trade_exec.get_portfolio()
        self.balance_label.setText(f'Cash Balance: ${port["cash"]:.2f}')
        self.bank_label.setText(f'Bank Balance: ${port["bank"]:.2f}')
        # Update portfolio table
        holdings = port['holdings']
        self.port_table.setRowCount(len(holdings))
        for i, (sym, qty) in enumerate(holdings.items()):
            self.port_table.setItem(i, 0, QTableWidgetItem(str(sym)))
            self.port_table.setItem(i, 1, QTableWidgetItem(str(qty)))
        # Update trade log
        log = self.trade_exec.get_trade_log()
        self.log_table.setRowCount(len(log))
        for i, entry in enumerate(log):
            self.log_table.setItem(i, 0, QTableWidgetItem(str(i+1)))
            self.log_table.setItem(i, 1, QTableWidgetItem(entry.get('action', '')))
            self.log_table.setItem(i, 2, QTableWidgetItem(entry.get('symbol', '')))
            self.log_table.setItem(i, 3, QTableWidgetItem(str(entry.get('quantity', ''))))
            self.log_table.setItem(i, 4, QTableWidgetItem(str(entry.get('price', ''))))
            self.log_table.setItem(i, 5, QTableWidgetItem(entry.get('status', '')))

    def buy_stock(self):
        # Placeholder for buy logic
        pass

    def sell_stock(self):
        # Placeholder for sell logic
        pass

    def top_up(self):
        try:
            amount = float(self.topup_input.text())
        except ValueError:
            QMessageBox.warning(self, 'Input Error', 'Amount must be a number.')
            return
        if self.trade_exec.top_up(amount):
            self.refresh()
        else:
            QMessageBox.warning(self, 'Bank Error', 'Insufficient bank balance.')

    def withdraw(self):
        try:
            amount = float(self.topup_input.text())
        except ValueError:
            QMessageBox.warning(self, 'Input Error', 'Amount must be a number.')
            return
        if self.trade_exec.withdraw(amount):
            self.refresh()
        else:
            QMessageBox.warning(self, 'Withdraw Error', 'Insufficient cash balance.')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MockTradingApp()
    window.show()
    sys.exit(app.exec_())
