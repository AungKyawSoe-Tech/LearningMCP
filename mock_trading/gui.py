import tkinter as tk
from tkinter import ttk, messagebox
from agents.base_agent import BaseAgent
from trade_execution import TradeExecution

class SimpleAgent(BaseAgent):
    def decide_action(self, market_state):
        # Example: always buy 10 shares of 'AAPL' at given price
        return {'symbol': 'AAPL', 'action': 'buy', 'quantity': 10, 'price': market_state.get('price', 100.0)}

class MockTradingGUI:
    def __init__(self, root):
        self.root = root
        self.root.title('Mock Trading GUI')
        self.agent = SimpleAgent('DemoAgent')
        self.trade_exec = TradeExecution()
        self.setup_ui()

    def setup_ui(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.grid(row=0, column=0, sticky='nsew')

        ttk.Label(frame, text='Stock Symbol:').grid(row=0, column=0)
        self.symbol_entry = ttk.Entry(frame)
        self.symbol_entry.insert(0, 'AAPL')
        self.symbol_entry.grid(row=0, column=1)

        ttk.Label(frame, text='Price:').grid(row=1, column=0)
        self.price_entry = ttk.Entry(frame)
        self.price_entry.insert(0, '100.0')
        self.price_entry.grid(row=1, column=1)

        ttk.Label(frame, text='Quantity:').grid(row=2, column=0)
        self.qty_entry = ttk.Entry(frame)
        self.qty_entry.insert(0, '10')
        self.qty_entry.grid(row=2, column=1)

        self.trade_btn = ttk.Button(frame, text='Execute Trade', command=self.execute_trade)
        self.trade_btn.grid(row=3, column=0, columnspan=2, pady=10)

        self.result_text = tk.Text(frame, height=10, width=50)
        self.result_text.grid(row=4, column=0, columnspan=2)

    def execute_trade(self):
        symbol = self.symbol_entry.get()
        try:
            price = float(self.price_entry.get())
            quantity = int(self.qty_entry.get())
        except ValueError:
            messagebox.showerror('Input Error', 'Price must be a float and quantity an integer.')
            return
        market_state = {'symbol': symbol, 'price': price}
        order = self.agent.decide_action(market_state)
        order['symbol'] = symbol
        order['price'] = price
        order['quantity'] = quantity
        self.trade_exec.execute_order(order)
        self.agent.log_action(order)
        self.update_results()

    def update_results(self):
        self.result_text.delete('1.0', tk.END)
        portfolio = self.trade_exec.get_portfolio()
        trades = self.trade_exec.get_trade_log()
        self.result_text.insert(tk.END, f"Portfolio: {portfolio}\n")
        self.result_text.insert(tk.END, "Trade Log:\n")
        for trade in trades:
            self.result_text.insert(tk.END, f"{trade}\n")

def main():
    root = tk.Tk()
    app = MockTradingGUI(root)
    root.mainloop()

if __name__ == '__main__':
    main()
