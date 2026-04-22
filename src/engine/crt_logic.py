from typing import List
from src.utils.models import Candle

class CRTRange:
    def __init__(self, candles: List[Candle]):
        self.candles = candles
        self.high = max(c.high for c in candles)
        self.low = min(c.low for c in candles)
        self.equilibrium = (self.high + self.low) / 2

    def is_price_above_equilibrium(self, current_price: float) -> bool:
        return current_price > self.equilibrium

    def __repr__(self):
        return f"CRT(High: {self.high}, Low: {self.low}, Eq: {self.equilibrium})"