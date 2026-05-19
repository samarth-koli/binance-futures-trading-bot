from typing import Optional, List
from binance.exceptions import BinanceAPIException, BinanceOrderException
from .client import get_client
from .logging_config import setup_logger

logger = setup_logger(__name__)

def place_market_order(symbol: str, side: str, quantity: float) -> dict:
    client = get_client()
    try:
        logger.debug(f"Placing MARKET order: symbol={symbol}, side={side}, quantity={quantity}")
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logger.debug(f"MARKET order response: {response}")
        return response
    except (BinanceAPIException, BinanceOrderException, Exception) as e:
        logger.error(f"Error placing MARKET order: {str(e)}", exc_info=True)
        raise

def place_limit_order(symbol: str, side: str, quantity: float, price: float) -> dict:
    client = get_client()
    try:
        logger.debug(f"Placing LIMIT order: symbol={symbol}, side={side}, quantity={quantity}, price={price}")
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        logger.debug(f"LIMIT order response: {response}")
        return response
    except (BinanceAPIException, BinanceOrderException, Exception) as e:
        logger.error(f"Error placing LIMIT order: {str(e)}", exc_info=True)
        raise

def place_stop_limit_order(symbol: str, side: str, quantity: float, price: float, stop_price: float) -> dict:
    client = get_client()
    try:
        logger.debug(f"Placing STOP_LIMIT order: symbol={symbol}, side={side}, quantity={quantity}, price={price}, stop_price={stop_price}")
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP",
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            timeInForce="GTC"
        )
        logger.debug(f"STOP_LIMIT order response: {response}")
        return response
    except (BinanceAPIException, BinanceOrderException, Exception) as e:
        logger.error(f"Error placing STOP_LIMIT order: {str(e)}", exc_info=True)
        raise

def get_account_balance() -> List[dict]:
    client = get_client()
    try:
        logger.debug("Fetching account balance")
        balances = client.futures_account_balance()
        logger.debug(f"Account balance response: {balances}")
        return [asset for asset in balances if float(asset["balance"]) > 0]
    except (BinanceAPIException, Exception) as e:
        logger.error(f"Error fetching account balance: {str(e)}", exc_info=True)
        raise

def get_open_positions() -> List[dict]:
    client = get_client()
    try:
        logger.debug("Fetching open positions")
        positions = client.futures_position_information()
        logger.debug(f"Open positions response: {positions}")
        return [pos for pos in positions if float(pos["positionAmt"]) != 0]
    except (BinanceAPIException, Exception) as e:
        logger.error(f"Error fetching open positions: {str(e)}", exc_info=True)
        raise
