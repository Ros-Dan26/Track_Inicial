class InMemoryUnitOfWork:
    def __init__(self):
        self.orders = InMemoryUnitOfWork

    def __enter__(self):
        return self
    
    def __exit__(self, *args):
        pass

    def commit(self):
        pass