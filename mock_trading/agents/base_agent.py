from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseAgent(ABC):
    """
    Abstract base class for trading agents.
    """
    def __init__(self, name: str):
        self.name = name
        self.portfolio = {}
        self.logs = []

    @abstractmethod
    def decide_action(self, market_state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decide on an action (buy/sell/hold) based on the current market state.
        Returns an order dict or None.
        """
        pass

    def set_portfolio(self, portfolio: Dict[str, Any]):
        self.portfolio = portfolio

    def get_results(self):
        return self.logs

    def log_action(self, action: Dict[str, Any]):
        self.logs.append(action)
