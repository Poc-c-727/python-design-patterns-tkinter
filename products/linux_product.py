import tkinter as tk

from products.abstract_products import AbstractButton, AbstractLabel


class LinuxLabel(AbstractLabel):
    def create(self, parent):
        return tk.Label(parent, text="Sistema Operacional: Linux")


class LinuxButton(AbstractButton):
    def create(self, parent):
        return tk.Button(parent, text="Botão Linux")
