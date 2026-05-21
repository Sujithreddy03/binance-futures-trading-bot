from bot.logging_config import setup_logger

logger = setup_logger()


class OrderManager:

    def __init__(self, client):

        self.client = client

    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ):

        logger.info(
            f"Placing MARKET order | "
            f"Symbol={symbol} | "
            f"Side={side} | "
            f"Quantity={quantity}"
        )

        try:

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logger.info(
                f"Market order successful | "
                f"Order ID={response['orderId']}"
            )

            return response

        except Exception as error:

            logger.error(
                f"Market order failed: {error}"
            )

            raise

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float
    ):

        logger.info(
            f"Placing LIMIT order | "
            f"Symbol={symbol} | "
            f"Side={side} | "
            f"Quantity={quantity} | "
            f"Price={price}"
        )

        try:

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logger.info(
                f"Limit order successful | "
                f"Order ID={response['orderId']}"
            )

            return response

        except Exception as error:

            logger.error(
                f"Limit order failed: {error}"
            )

            raise