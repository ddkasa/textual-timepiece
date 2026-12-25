from textual.app import App, ComposeResult
from textual_timepiece.pickers import DateTimeDurationPicker
from whenever import PlainDateTime


class DateTimeDurationPickerApp(App[None]):
    
    def compose(self) -> ComposeResult:
        now = PlainDateTime(2025, 2, 10, 12, 13)
        yield (dp := DateTimeDurationPicker(now, now.add(days=1, hours=5, naive_arithmetic_ok=True,)))
        dp.set_reactive(DateTimeDurationPicker.expanded, True)


if __name__ == "__main__":
    DateTimeDurationPickerApp().run()
