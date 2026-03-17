from factories.abstract_factory import AbstractFactory
from products.windows_product import WindowsButton, WindowsLabel


class WindowsFactory(AbstractFactory):
    def create_label(self):
        return WindowsLabel()

    def create_button(self):
        return WindowsButton()
