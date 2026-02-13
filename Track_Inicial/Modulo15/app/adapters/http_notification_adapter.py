class HttpNotificationAdapter:
    def __init__(self):
        self.sent_notifications = []

    def notify_order_created(self, order):
        self.sent_notifications.append(
            {"order_id": order.id, "description": order.description}
        )