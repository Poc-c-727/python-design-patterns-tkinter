import tkinter as tk
from tkinter import messagebox

from factories.linux_factory import LinuxFactory
from factories.mac_factory import MacFactory
from factories.windows_factory import WindowsFactory
from memento_pattern import Caretaker, Originator
from proxy_pattern import ProxyService


class MainScreen(tk.Frame):
    """
    Tela principa que dependendo do botão precionado chama o método 'show_os_screen' passando
    para ela o factory específico do botão.
    """

    def __init__(self, master):
        """'master' é o objeto da classe 'App'"""
        super().__init__(master)

        tk.Label(self, text="Escolha o Sistema Operacional").pack(pady=20)

        tk.Button(
            self, text="Linux", command=lambda: master.show_os_screen(LinuxFactory())
        ).pack()

        tk.Button(
            self, text="MacOS", command=lambda: master.show_os_screen(MacFactory())
        ).pack()

        tk.Button(
            self,
            text="Windows",
            command=lambda: master.show_os_screen(WindowsFactory()),
        ).pack()


class OSScreen(tk.Frame):
    """
    Carrega uma tela com um Label e um botão específico da factory e um botão que leva para a
    próxima tela
    """

    def __init__(self, master, factory):
        super().__init__(master)

        self.factory = factory

        self.build_ui()

    def build_ui(self):
        label = self.factory.create_label().create(self)
        label.pack(pady=20)

        button = self.factory.create_button().create(self)
        button.pack(pady=10)

        tk.Button(
            self,
            text="Ir para Proxy + Memento",
            command=lambda: self.master.show_pattern_screen(),
        ).pack(pady=20)

        tk.Button(self, text="Voltar", command=lambda: self.master.show_main()).pack()


class PatternScreen(tk.Frame):
    def __init__(self, master):
        super().__init__(master)

        self.proxy = ProxyService()
        self.originator = Originator()
        self.caretaker = Caretaker()

        tk.Label(self, text="Proxy + Memento").pack(pady=10)

        self.entry = tk.Entry(self)
        self.entry.pack(pady=10)

        tk.Button(self, text="Executar ação (Proxy)", command=self.run_proxy).pack(
            pady=5
        )

        tk.Button(self, text="Salvar estado (Memento)", command=self.save_state).pack(
            pady=5
        )

        tk.Button(self, text="Restaurar estado", command=self.restore_state).pack(
            pady=5
        )

        tk.Button(
            self, text="Voltar ao início", command=lambda: master.show_main()
        ).pack(pady=20)

    def run_proxy(self):

        result = self.proxy.request()
        messagebox.showinfo("Proxy", result)

    def save_state(self):

        text = self.entry.get()

        self.originator.set_state(text)

        memento = self.originator.save()

        self.caretaker.add(memento)

    def restore_state(self):

        memento = self.caretaker.get_last()

        if memento:
            self.originator.restore(memento)

            self.entry.delete(0, tk.END)

            self.entry.insert(0, self.originator.state)
