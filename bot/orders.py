import logging
import bot.logging_config

from bot.client import client
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)


def place_order(symbol, side, order_type, quantity, price=None):

    validate_side(side)
    validate_order_type(order_type)
    validate_quantity(quantity)

    try:

        if order_type.upper() == "MARKET":

            order = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="MARKET",
                quantity=quantity
            )

        else:

            order = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logging.info(order)
        logging.info(f"Order placed successfully: {order}")

        return order

    except Exception as e:
        logging.error(f"Order failed: {str(e)}")
        raise