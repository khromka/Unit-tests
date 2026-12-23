# Order-Unit-Tests

Модульні тести (pytest) для системи замовлення їжі з `order.py`.

## Структура

```
Order-Unit-Tests/
├── order.py          # код, який тестується
├── test_order.py     # тести
├── requirements.txt  # залежності
└── README.md
```

## Запуск

Потрібен встановлений Python 3.

### Windows (PowerShell)

Відкрийте термінал у папці проєкту та виконайте:

```
python -m pip install -r requirements.txt
python -m pytest -v
```

Залежності достатньо встановити один раз.

### PyCharm

File → Open → папка `Order-Unit-Tests`, далі вкладка Terminal і ті самі команди.

### Очікуваний результат

Біля кожного тесту `PASSED`, у кінці `35 passed`.

### Можливі проблеми

| Проблема | Рішення |
|---|---|
| `python` не розпізнається | замість `python` пишіть `py` |
| `No module named pytest` | встановіть залежності тією ж командою (`python` або `py`), якою запускаєте тести |
| `no tests ran` | перейдіть у папку, де лежить `test_order.py` |

## Що перевіряється

| Група | Перевірки |
|---|---|
| Валідація | порожні код і назва, ціна ≤ 0, кількість ≤ 0, неправильний тип у `add_item` |
| Операції | проміжна сума, об’єднання однакових позицій, видалення (зокрема відсутньої) |
| Розрахунки | порожнє замовлення, сервісний збір і його межі, порядок «збір, потім промокод» |
| Промокоди | чинні, нечинні, регістр і пробіли, заміна промокоду |
| Конфігурація | відсоток збору чи промокоду поза межами 0–100 |

## Особливості поведінки коду

- Некоректні відсотки в `PricingConfig` виявляються не під час створення, а в `apply_promo()` (промокод) і `total()` (збір).
- `add_item()` змінює кількість у раніше доданому об’єкті `OrderItem`.
- Якщо повторно додати той самий код з іншою ціною, залишиться перша ціна.


Result:
platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\Python315\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\Іван\PycharmProjects\Order-Unit-Tests
plugins: cov-7.1.0
collected 35 items

test_order.py::test_menu_item_invalid[-\u041f\u0456\u0446\u0430-100] PASSED                                      [  2%]
test_order.py::test_menu_item_invalid[None-\u041f\u0456\u0446\u0430-100] PASSED                                  [  5%]
test_order.py::test_menu_item_invalid[P1--100] PASSED                                                            [  8%]
test_order.py::test_menu_item_invalid[P1-None-100] PASSED                                                        [ 11%]
test_order.py::test_menu_item_invalid[P1-\u041f\u0456\u0446\u0430-0] PASSED                                      [ 14%]
test_order.py::test_menu_item_invalid[P1-\u041f\u0456\u0446\u0430--1] PASSED                                     [ 17%]
test_order.py::test_order_item_invalid_quantity[0] PASSED                                                        [ 20%]
test_order.py::test_order_item_invalid_quantity[-1] PASSED                                                       [ 22%]
test_order.py::test_add_item_wrong_type[None] PASSED                                                             [ 25%]
test_order.py::test_add_item_wrong_type[pizza] PASSED                                                            [ 28%]
test_order.py::test_add_item_wrong_type[1] PASSED                                                                [ 31%]
test_order.py::test_add_item_wrong_type[bad_item3] PASSED                                                        [ 34%]
test_order.py::test_empty_order PASSED                                                                           [ 37%]
test_order.py::test_subtotal_single_item PASSED                                                                  [ 40%]
test_order.py::test_subtotal_several_items PASSED                                                                [ 42%]
test_order.py::test_same_item_is_merged PASSED                                                                   [ 45%]
test_order.py::test_remove_item PASSED                                                                           [ 48%]
test_order.py::test_remove_missing_item PASSED                                                                   [ 51%]
test_order.py::test_service_fee_applied PASSED                                                                   [ 54%]
test_order.py::test_service_fee_boundaries[0-100.0] PASSED                                                       [ 57%]
test_order.py::test_service_fee_boundaries[100-200.0] PASSED                                                     [ 60%]
test_order.py::test_promo_applied_after_service_fee PASSED                                                       [ 62%]
test_order.py::test_valid_promo[FOOD10-94.5] PASSED                                                              [ 65%]
test_order.py::test_valid_promo[SPRING5-99.75] PASSED                                                            [ 68%]
test_order.py::test_valid_promo[FREE100-0.0] PASSED                                                              [ 71%]
test_order.py::test_valid_promo[  food10  -94.5] PASSED                                                          [ 74%]
test_order.py::test_invalid_promo[] PASSED                                                                       [ 77%]
test_order.py::test_invalid_promo[   ] PASSED                                                                    [ 80%]
test_order.py::test_invalid_promo[None] PASSED                                                                   [ 82%]
test_order.py::test_invalid_promo[WRONG] PASSED                                                                  [ 85%]
test_order.py::test_new_promo_replaces_previous PASSED                                                           [ 88%]
test_order.py::test_promo_percent_out_of_range[-1] PASSED                                                        [ 91%]
test_order.py::test_promo_percent_out_of_range[101] PASSED                                                       [ 94%]
test_order.py::test_service_fee_out_of_range[-1] PASSED                                                          [ 97%]
test_order.py::test_service_fee_out_of_range[101] PASSED                                                         [100%]

================================================= 35 passed in 0.28s ==================================================
