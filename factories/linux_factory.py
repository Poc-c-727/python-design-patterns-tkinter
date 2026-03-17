from factories.abstract_factory import AbstractFactory
from products.linux_product import LinuxButton, LinuxLabel


class LinuxFactory(AbstractFactory):
    def create_label(self):
        return LinuxLabel()

    def create_button(self):
        return LinuxButton()
