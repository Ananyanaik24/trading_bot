import click

from bot.orders import OrderManager
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)


@click.command()
@click.option("--symbol", required=True)
@click.option("--side", required=True)
@click.option("--type", "order_type", required=True)
@click.option("--quantity", required=True, type=float)
@click.option("--price", required=False, type=float)

def run(
    symbol,
    side,
    order_type,
    quantity,
    price
):

    try:

        side = validate_side(side)

        order_type = validate_order_type(
            order_type
        )

        quantity = validate_quantity(
            quantity
        )

        manager = OrderManager()

        print("\n==========")
        print("ORDER REQUEST")
        print("==========")

        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")

        if order_type == "MARKET":

            response = (
                manager.place_market_order(
                    symbol,
                    side,
                    quantity
                )
            )

        else:

            price = validate_price(price)

            print(f"Price: {price}")

            response = (
                manager.place_limit_order(
                    symbol,
                    side,
                    quantity,
                    price
                )
            )

        print("\nSUCCESS")
        print(f"Order ID: {response['orderId']}")
        print(f"Status: {response['status']}")
        print(f"Executed Qty: {response['executedQty']}")

    except Exception as e:

        print(f"\nERROR: {e}")


if __name__ == "__main__":
    run()