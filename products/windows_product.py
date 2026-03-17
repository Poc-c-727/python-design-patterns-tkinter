import tkinter as tk

from products.abstract_products import AbstractButton, AbstractLabel


class WindowsLabel(AbstractLabel):
    def create(self, parent):
        return tk.Label(parent, text="Sistema Operacional: Windows")


class WindowsButton(AbstractButton):
    def create(self, parent):
        return tk.Button(parent, text="Botão Windows")
