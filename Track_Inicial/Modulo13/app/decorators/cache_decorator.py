from functools import wraps

def cache_results(func):
    cache = {}

    @wraps(func)
    def wrapper(*args):
        if args in cache:
            return cache[args]
        
        result = func(*args)
        cache[args] = result    
        return result
    
    return wrapper


# uso
class ExpesiveCalculator:
    @cache_results
    def compute(self, x: int) -> int:
        print("Calculando...")
        return x * x