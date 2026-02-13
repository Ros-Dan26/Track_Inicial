class JsonOrderPresenter:
    def __init__(self):
        self.response = None

    def present(self, order):
        self.response = {
            "id": order.id,
            "description": order.description
        }