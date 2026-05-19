import typer
from typing import Optional

def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()
    if not symbol or not symbol.endswith("USDT"):
        raise typer.BadParameter("Symbol must be non-empty and end with 'USDT' (e.g., BTCUSDT).")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise typer.BadParameter("Side must be 'BUY' or 'SELL'.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT", "STOP_LIMIT"]:
        raise typer.BadParameter("Order type must be 'MARKET', 'LIMIT', or 'STOP_LIMIT'.")
    return order_type

def validate_quantity(qty: float) -> float:
    if qty <= 0:
        raise typer.BadParameter("Quantity must be greater than 0.")
    return qty

def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    if order_type in ["LIMIT", "STOP_LIMIT"]:
        if price is None or price <= 0:
            raise typer.BadParameter(f"Price is required and must be > 0 for {order_type} orders.")
    return price

def validate_stop_price(stop_price: Optional[float], order_type: str) -> Optional[float]:
    if order_type == "STOP_LIMIT":
        if stop_price is None or stop_price <= 0:
            raise typer.BadParameter("Stop price is required and must be > 0 for STOP_LIMIT orders.")
    return stop_price
