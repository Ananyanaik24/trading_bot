from bot.logging_config import logger


class OrderManager:

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        response = {
            "orderId": "TEST123",
            "status": "FILLED",
            "executedQty": quantity,
            "avgPrice": "105000"
        }

        logger.info(
            f"MARKET REQUEST: {symbol} {side} {quantity}"
        )

        logger.info(
            f"MARKET RESPONSE: {response}"
        )

        return response

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        response = {
            "orderId": "TEST456",
            "status": "NEW",
            "executedQty": 0,
            "price": price
        }

        logger.info(
            f"LIMIT REQUEST: {symbol} {side} {quantity} {price}"
        )

        logger.info(
            f"LIMIT RESPONSE: {response}"
        )

        return response