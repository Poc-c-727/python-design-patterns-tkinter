from factories.abstract_factory import AbstractFactory
from products.mac_product import MacButton, MacLabel


class MacFactory(AbstractFactory):
    def create_label(self):
        return MacLabel()

    def create_button(self):
        return MacButton()
