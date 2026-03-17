import tkinter as tk
from abc import ABC, abstractmethod


class AbstractLabel(ABC):
    @abstractmethod
    def create(self, parent):
        return tk.Label(parent, text="Sistema Operacional")


class AbstractButton(ABC):
    @abstractmethod
    def create(self, parent):
        return tk.Button(parent, text="Botão")
