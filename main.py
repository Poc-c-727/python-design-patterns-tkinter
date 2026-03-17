import tkinter as tk

from screens import MainScreen, OSScreen, PatternScreen


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Design Patterns GUI")
        self.geometry("400x300")

        self.current_screen = None

        self.show_main()

    def clear_screen(self):
        """Lipa a janela se algum frame estiver carregado"""
        if self.current_screen:
            self.current_screen.destroy()

    def show_main(self):
        """Carrega a tela com os botões dos sistemas operacionais"""
        self.clear_screen()

        self.current_screen = MainScreen(self)
        self.current_screen.pack(fill="both", expand=True)

    def show_os_screen(self, factory):
        """
        Carrega a tela específica de cada sistema operacional dependendo de qual botão foi
        precionado na tela principal
        """
        self.clear_screen()

        self.current_screen = OSScreen(self, factory)
        self.current_screen.pack(fill="both", expand=True)

    def show_pattern_screen(self):
        """Carrega a tela que demonstra os conceitos de Proxy e Memento"""
        self.clear_screen()

        self.current_screen = PatternScreen(self)
        self.current_screen.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = App()
    app.mainloop()
