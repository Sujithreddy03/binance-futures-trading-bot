import argparse

from colorama import Fore, init

from bot.client import BinanceFuturesClient

from bot.orders import OrderManager

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

from bot.logging_config import setup_logger

init(autoreset=True)

logger = setup_logger()


def print_order_summary(args):

    print("\n" + "=" * 50)

    print(Fore.CYAN + "ORDER REQUEST SUMMARY")

    print("=" * 50)

    print(f"Symbol      : {args.symbol}")
    print(f"Side        : {args.side}")
    print(f"Order Type  : {args.order_type}")
    print(f"Quantity    : {args.quantity}")

    if args.order_type == "LIMIT":

        print(f"Price       : {args.price}")

    print("=" * 50 + "\n")


def print_order_response(response):

    print(Fore.GREEN + "\nORDER EXECUTED SUCCESSFULLY\n")

    print("=" * 50)

    print(f"Order ID        : {response.get('orderId')}")
    print(f"Status          : {response.get('status')}")
    print(f"Executed Qty    : {response.get('executedQty')}")
    print(f"Average Price   : {response.get('avgPrice')}")

    print("=" * 50 + "\n")


def run_cli():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair symbol"
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL"
    )

    parser.add_argument(
        "--type",
        dest="order_type",
        required=True,
        help="MARKET or LIMIT"
    )

    parser.add_argument(
        "--qty",
        dest="quantity",
        type=float,
        required=True,
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Price for LIMIT order"
    )

    args = parser.parse_args()

    try:

        args.side = validate_side(args.side)

        args.order_type = validate_order_type(
            args.order_type
        )

        validate_quantity(args.quantity)

        if args.order_type == "LIMIT":

            validate_price(args.price)

        print_order_summary(args)

        client_wrapper = BinanceFuturesClient()

        client = client_wrapper.get_client()

        order_manager = OrderManager(client)

        if args.order_type == "MARKET":

            response = order_manager.place_market_order(
                symbol=args.symbol.upper(),
                side=args.side,
                quantity=args.quantity
            )

        else:

            response = order_manager.place_limit_order(
                symbol=args.symbol.upper(),
                side=args.side,
                quantity=args.quantity,
                price=args.price
            )

        print_order_response(response)

    except Exception as error:

        logger.error(error)

        print(
            Fore.RED +
            f"\nERROR: {error}\n"
        )