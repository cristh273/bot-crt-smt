from pydantic import BaseModel
from datetime import datetime

class Candle(BaseModel):
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float

    @property
    def midpoint(self) -> float:
        """Calcula el Equilibrium (50%) de la vela."""
        return (self.high + self.low) / 2