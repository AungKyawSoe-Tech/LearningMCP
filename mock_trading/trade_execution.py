from typing import Dict, Any, List

class TradeExecution:
    """
    Simulates trade execution and manages portfolio state.
    """
    def __init__(self, initial_cash: float = 10000.0, initial_bank: float = 10000.0, buy_fee: float = 0.05, sell_fee: float = 0.02):
        self.cash = initial_cash
        self.bank = initial_bank
        self.buy_fee = buy_fee
        self.sell_fee = sell_fee
        self.holdings = {}
        self.trade_log = []

    def execute_order(self, order: Dict[str, Any]):
        """
        Processes a buy/sell order and updates portfolio.
        Order format: {'symbol': str, 'action': 'buy'|'sell', 'quantity': int, 'price': float}
        Applies commission/fees.
        """
        symbol = order['symbol']
        action = order['action']
        quantity = order['quantity']
        price = order['price']
        if action == 'buy':
            total_cost = quantity * price
            fee = total_cost * self.buy_fee
            total = total_cost + fee
            if self.cash >= total:
                self.cash -= total
                self.holdings[symbol] = self.holdings.get(symbol, 0) + quantity
                self.trade_log.append({**order, 'status': 'filled', 'fee': fee, 'total': total})
            else:
                self.trade_log.append({**order, 'status': 'rejected', 'reason': 'Insufficient cash', 'fee': fee, 'total': total})
        elif action == 'sell':
            if self.holdings.get(symbol, 0) >= quantity:
                proceeds = quantity * price
                fee = proceeds * self.sell_fee
                net = proceeds - fee
                self.cash += net
                self.holdings[symbol] -= quantity
                self.trade_log.append({**order, 'status': 'filled', 'fee': fee, 'total': net})
            else:
                self.trade_log.append({**order, 'status': 'rejected', 'reason': 'Insufficient holdings'})
        else:
            self.trade_log.append({**order, 'status': 'rejected', 'reason': 'Invalid action'})

    def get_portfolio(self) -> Dict[str, Any]:
        return {'cash': self.cash, 'holdings': self.holdings.copy(), 'bank': self.bank}
    def get_bank_balance(self) -> float:
        return self.bank

    def top_up(self, amount: float) -> bool:
        if self.bank >= amount:
            self.bank -= amount
            self.cash += amount
            return True
        return False

    def withdraw(self, amount: float) -> bool:
        if self.cash >= amount:
            self.cash -= amount
            self.bank += amount
            return True
        return False

    def get_trade_log(self) -> List[Dict[str, Any]]:
        return self.trade_log.copy()
