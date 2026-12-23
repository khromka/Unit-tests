from unittest.mock import patch

import pytest

from order import FoodOrder, MenuItem, OrderItem, PricingConfig


# ---------- Фікстури та допоміжні функції ----------

@pytest.fixture
def pizza():
    return MenuItem("P1", "Піца", 200.0)


@pytest.fixture
def cola():
    return MenuItem("C1", "Кола", 35.5)


@pytest.fixture
def order():
    return FoodOrder()


def order_for(price, pricing=None):
    """Замовлення з однією позицією заданої ціни."""
    result = FoodOrder(pricing)
    result.add_item(OrderItem(MenuItem("X", "Страва", price)))
    return result


# ---------- Валідація ----------

@pytest.mark.parametrize("code, name, price", [
    ("", "Піца", 100),
    (None, "Піца", 100),
    ("P1", "", 100),
    ("P1", None, 100),
    ("P1", "Піца", 0),
    ("P1", "Піца", -1),
])
def test_menu_item_invalid(code, name, price):
    with pytest.raises(ValueError):
        MenuItem(code, name, price)


@pytest.mark.parametrize("quantity", [0, -1])
def test_order_item_invalid_quantity(pizza, quantity):
    with pytest.raises(ValueError):
        OrderItem(pizza, quantity)


@pytest.mark.parametrize("bad_item", [None, "pizza", 1, MenuItem("P1", "Піца", 1)])
def test_add_item_wrong_type(order, bad_item):
    with pytest.raises(TypeError):
        order.add_item(bad_item)


# ---------- Операції із замовленням ----------

def test_empty_order(order):
    assert order.subtotal() == 0
    assert order.total() == 0


def test_subtotal_single_item(order, pizza):
    order.add_item(OrderItem(pizza, 2))
    assert order.subtotal() == pytest.approx(400.0)


def test_subtotal_several_items(order, pizza, cola):
    order.add_item(OrderItem(pizza, 2))
    order.add_item(OrderItem(cola, 3))
    assert len(order.items) == 2
    assert order.subtotal() == pytest.approx(506.5)


def test_same_item_is_merged(order, pizza):
    order.add_item(OrderItem(pizza, 1))
    order.add_item(OrderItem(pizza, 2))
    assert len(order.items) == 1
    assert order.items[0].quantity == 3
    assert order.subtotal() == pytest.approx(600.0)


def test_remove_item(order, pizza, cola):
    order.add_item(OrderItem(pizza))
    order.add_item(OrderItem(cola))
    order.remove_item("P1")
    assert [it.menu_item.code for it in order.items] == ["C1"]
    assert order.subtotal() == pytest.approx(35.5)


def test_remove_missing_item(order, pizza):
    order.add_item(OrderItem(pizza))
    with pytest.raises(ValueError):
        order.remove_item("NOPE")
    assert len(order.items) == 1


# ---------- Розрахунки ----------

def test_service_fee_applied():
    assert order_for(100.0).total() == pytest.approx(105.0)


@pytest.mark.parametrize("percent, expected", [(0, 100.0), (100, 200.0)])
def test_service_fee_boundaries(percent, expected):
    pricing = PricingConfig(service_fee_percent=percent)
    assert order_for(100.0, pricing).total() == pytest.approx(expected)


def test_promo_applied_after_service_fee():
    # Для відсотків порядок майже не впливає на суму, тому додатково
    # перевіряємо, що збір рахується від повної суми, а не зі знижкою.
    order = order_for(100.0)
    order.apply_promo("FOOD10")
    with patch.object(order, "service_fee_amount",
                      wraps=order.service_fee_amount) as fee:
        assert order.total() == pytest.approx(94.5)
    fee.assert_called_once_with(100.0)


# ---------- Промокоди ----------

@pytest.mark.parametrize("code, expected", [
    ("FOOD10", 94.5),
    ("SPRING5", 99.75),
    ("FREE100", 0.0),
    ("  food10  ", 94.5),
])
def test_valid_promo(code, expected):
    order = order_for(100.0)
    order.apply_promo(code)
    assert order.total() == pytest.approx(expected)


@pytest.mark.parametrize("code", ["", "   ", None, "WRONG"])
def test_invalid_promo(order, code):
    with pytest.raises(ValueError):
        order.apply_promo(code)
    assert order.applied_promo is None


def test_new_promo_replaces_previous():
    order = order_for(100.0)
    order.apply_promo("FOOD10")
    order.apply_promo("SPRING5")
    assert order.total() == pytest.approx(99.75)


# ---------- Невалідна конфігурація ----------

@pytest.mark.parametrize("percent", [-1, 101])
def test_promo_percent_out_of_range(percent):
    order = FoodOrder(PricingConfig(promo_discounts={"BAD": percent}))
    with pytest.raises(ValueError, match="promo out of range"):
        order.apply_promo("BAD")
    assert order.applied_promo is None


@pytest.mark.parametrize("percent", [-1, 101])
def test_service_fee_out_of_range(percent):
    order = order_for(100.0, PricingConfig(service_fee_percent=percent))
    with pytest.raises(ValueError, match="service fee out of range"):
        order.total()