from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, Static, Input, Button, Digits
import sqlite3

class MenuScreen(Digits):
    def compose(self) -> ComposeResult:
        yield Static("Welcome to Flashcard App!")

class FlashcardApp(App):

    BINDINGS = []

    def compose(self) -> ComposeResult:
        self.page = MenuScreen()
        yield Header()
        yield self.page
        yield Footer()

if __name__ == "__main__":
    app = FlashcardApp()
    app.run()
