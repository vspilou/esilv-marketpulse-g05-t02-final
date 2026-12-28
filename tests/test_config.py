from src import config


def test_three_distinct_tickers():
    assert len(config.TICKERS) == 3
    assert len(set(config.TICKERS)) == 3


def test_apple_is_excluded():
    assert "AAPL" not in config.TICKERS


def test_period_is_about_one_year():
    days = (config.END - config.START).days
    assert 360 <= days <= 370


def test_every_ticker_has_a_name():
    assert set(config.NAMES) == set(config.TICKERS)
