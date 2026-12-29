def test_quoted_price_with_none_discount():
    from shoplite.services.inventory import quoted_price
    assert quoted_price(2499, None) == 2499
