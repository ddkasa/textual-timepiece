from textual.app import App, ComposeResult
from textual_timepiece.pickers import DateTimeDurationPicker
from whenever import ZonedDateTime, SYSTEM_TZ


class MiniPickerApp(App[None]):

    def compose(self) -> ComposeResult:
        yield DateTimeDurationPicker(ZonedDateTime.now(SYSTEM_TZ).to_plain(), classes="mini")


if __name__ == "__main__":
    MiniPickerApp().run()
