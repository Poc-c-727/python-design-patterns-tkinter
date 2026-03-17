from abc import ABC, abstractmethod

from products.abstract_products import AbstractButton, AbstractLabel


class AbstractFactory(ABC):
    @abstractmethod
    def create_label(self) -> AbstractLabel:
        pass

    @abstractmethod
    def create_button(self) -> AbstractButton:
        pass
