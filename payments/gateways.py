class BaseGateway:
    def create_payment(self, order, amount):
        return {'status': 'created', 'order_id': order.id, 'amount': amount}

    def verify_payment(self, payload):
        return {'status': 'success', 'payload': payload}


class StripeGateway(BaseGateway):
    pass


class PayPalGateway(BaseGateway):
    pass


class eSewaGateway(BaseGateway):
    pass


class KhaltiGateway(BaseGateway):
    pass


class ImePayGateway(BaseGateway):
    pass
