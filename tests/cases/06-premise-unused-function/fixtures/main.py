from utils import format_price, parse_date


def render_order(order):
    return (
        f"订单 {order['id']} | {format_price(order['total_cents'])}"
        f" | 下单于 {parse_date(order['created'])}"
    )


if __name__ == "__main__":
    demo = {"id": "A1001", "total_cents": 129900, "created": "2026-07-01"}
    print(render_order(demo))
