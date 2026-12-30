def test_quoted_price_discount():
    from shoplite.services.inventory import quoted_price
    assert quoted_price(100, 20) == 80
