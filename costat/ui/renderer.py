from rich.console import Console


class CliRenderer:
    SYMBOLS = {"pass": "✓", "fail": "✗", "working": "⠋", "info": "•"}

    def __init__(self, console: Console | None = None) -> None:
        self.console = console or Console()

    def status(self, label: str, state: str, detail: str = "") -> None:
        symbol = self.SYMBOLS.get(state, self.SYMBOLS["info"])
        message = f"{symbol}  {label}"
        if detail:
            message = f"{message}   {detail}"
        self.console.print(message)