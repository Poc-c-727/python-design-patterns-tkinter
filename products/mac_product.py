import tkinter as tk

from products.abstract_products import AbstractButton, AbstractLabel


class MacLabel(AbstractLabel):
    def create(self, parent):
        return tk.Label(parent, text="Sistema Operacional: MacOS")


class MacButton(AbstractButton):
    def create(self, parent):
        return tk.Button(parent, text="Botão MacOS")
