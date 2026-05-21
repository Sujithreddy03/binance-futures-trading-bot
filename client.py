import os

from dotenv import load_dotenv

from binance.client import Client

from bot.logging_config import setup_logger

load_dotenv()

logger = setup_logger()


class BinanceFuturesClient:

    def __init__(self):

        self.api_key = os.getenv("BINANCE_API_KEY")

        self.api_secret = os.getenv("BINANCE_SECRET_KEY")

        if not self.api_key or not self.api_secret:

            raise ValueError(
                "API credentials are missing in .env file"
            )

        try:

            self.client = Client(
                self.api_key,
                self.api_secret,
                testnet=True
            )

            self.client.FUTURES_URL = (
                "https://testnet.binancefuture.com/fapi"
            )

            logger.info(
                "Connected to Binance Futures Testnet"
            )

        except Exception as error:

            logger.error(
                f"Connection failed: {error}"
            )

            raise

    def get_client(self):

        return self.client