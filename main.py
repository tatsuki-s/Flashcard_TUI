from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, Static, Input, Button, Digits
from textual.containers import HorizontalGroup
import sqlite3

# class MenuScreen(Static):
#     def compose(self) -> ComposeResult:
#         yield Static("Welcome to Flashcard App!")


class Card(HorizontalGroup):
    DEFAULT_CSS = """
    Card Static {
        width: 1fr;           /* 1fr（1つの割合）ずつ均等に幅を分ける */
        content-align: center middle; /* 文字を真ん中に寄せる */
    }
    """ 
    def compose(self) ->  ComposeResult:
        yield Static("Word Here")
        yield Static("Buttons Here")

class FlashcardApp(App):

    BINDINGS = []

    def compose(self) -> ComposeResult:
        # self.page = MenuScreen()
        yield Header()
        # yield MenuScreen()
        yield Card()
        yield Footer()


# class PlayBook():
#     def __init__(self):
#         self.con = sqlite3.connect("words.db")
#         self.cur = self.con.cursor()
words = [("山", "mountain")]


if __name__ == "__main__":
    app = FlashcardApp()
    app.run()
