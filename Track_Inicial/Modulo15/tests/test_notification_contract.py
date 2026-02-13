from app.adapters.http_notification_adapter import HttpNotificationAdapter
from app.use_cases.create_order import CreateOrder

def test_notification_contract():
    notifier = HttpNotificationAdapter()

    class DummyRepo:
        def add(self, order):
            pass

        def get(self, order_id):
            return None
        
    use_case = CreateOrder(DummyRepo(), notifier)
    use_case.execute(1, "Order HTTP")

    assert len(notifier.sent_notifications) == 1
    assert notifier.sent_notifications[0]["order_id"] == 1