import typer
import sys
from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import print as rprint

from bot.validators import (
    validate_symbol, validate_side, validate_order_type,
    validate_quantity, validate_price, validate_stop_price
)
from bot.orders import (
    place_market_order, place_limit_order, place_stop_limit_order,
    get_account_balance, get_open_positions
)
from bot.logging_config import setup_logger

app = typer.Typer()
console = Console()
logger = setup_logger("cli")

@app.command()
def place_order(
    symbol: str = typer.Option(..., "--symbol", help="Trading symbol (e.g., BTCUSDT)"),
    side: str = typer.Option(..., "--side", help="Order side (BUY/SELL)"),
    order_type: str = typer.Option(..., "--type", help="Order type (MARKET/LIMIT/STOP_LIMIT)"),
    quantity: float = typer.Option(..., "--quantity", help="Order quantity"),
    price: Optional[float] = typer.Option(None, "--price", help="Order price (required for LIMIT/STOP_LIMIT)"),
    stop_price: Optional[float] = typer.Option(None, "--stop-price", help="Stop price (required for STOP_LIMIT)")
):
    try:
        # Validation
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)
        stop_price = validate_stop_price(stop_price, order_type)

        # Order Summary Panel
        summary_lines = [
            f"Symbol:      {symbol}",
            f"Side:        {side}",
            f"Type:        {order_type}",
            f"Qty:         {quantity}"
        ]
        if price is not None:
            summary_lines.append(f"Price:       {price}")
        if stop_price is not None:
            summary_lines.append(f"Stop Price:  {stop_price}")

        rprint(Panel("\n".join(summary_lines), title="Order Request Summary", border_style="cyan"))

        # Execute Order
        response = {}
        if order_type == "MARKET":
            response = place_market_order(symbol, side, quantity)
        elif order_type == "LIMIT":
            response = place_limit_order(symbol, side, quantity, price)
        elif order_type == "STOP_LIMIT":
            response = place_stop_limit_order(symbol, side, quantity, price, stop_price)

        # Success Output
        rprint("✅ [bold green]Order Placed Successfully[/bold green]")
        rprint(f"  Order ID   : {response.get('orderId')}")
        rprint(f"  Status     : {response.get('status')}")
        rprint(f"  Executed   : {response.get('executedQty')}")
        rprint(f"  Avg Price  : {response.get('avgPrice', 'N/A')}")

    except Exception as e:
        rprint(f"❌ [bold red]Error:[/bold red] {str(e)}")
        logger.error("CLI Error", exc_info=True)
        sys.exit(1)

@app.command()
def account():
    try:
        # Account Balance
        balances = get_account_balance()
        balance_table = Table(title="Account Balance", header_style="bold green")
        balance_table.add_column("Asset")
        balance_table.add_column("Balance")
        
        for asset in balances:
            balance_table.add_row(asset["asset"], asset["balance"])
        
        rprint(balance_table)

        # Open Positions
        positions = get_open_positions()
        if not positions:
            rprint("\nNo open positions.")
        else:
            pos_table = Table(title="Open Positions", header_style="bold yellow")
            pos_table.add_column("Symbol")
            pos_table.add_column("Size")
            pos_table.add_column("Entry Price")
            pos_table.add_column("Unrealized PnL")
            
            for pos in positions:
                pos_table.add_row(
                    pos["symbol"],
                    pos["positionAmt"],
                    pos["entryPrice"],
                    pos["unRealizedProfit"]
                )
            rprint(pos_table)

    except Exception as e:
        rprint(f"❌ [bold red]Error:[/bold red] {str(e)}")
        logger.error("CLI Error", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    app()
