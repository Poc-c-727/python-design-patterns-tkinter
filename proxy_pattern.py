class RealService:
    def request(self):
        return "Ação real executada!"


class ProxyService:
    def __init__(self):
        self.real_service = RealService()

    def request(self):
        print("Proxy verificando acesso...")
        return self.real_service.request()
