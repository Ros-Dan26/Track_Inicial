def test_cache_decorator():
    calls = {"count": 0}

    def slow_function(x):
        calls["count"] += 1
        return x * 2
    
    from app.decorators.cache_decorator import cache_results

    cached = cache_results(slow_function)

    assert cached(10) == 20
    assert cached(10) == 20
    assert calls["count"] == 1