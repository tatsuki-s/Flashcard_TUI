from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, Static, Input, Button
import sqlite3

class FlashcardApp(App):

    BINDINGS = []

    def compose(self) -> ComposeResult:
        self.msg = Static("")
        self.input = Input(placeholder="名前を入力")
        yield self.input
        yield Header()
        yield Footer()

if __name__ == "__main__":
    app = FlashcardApp()
    app.run()
