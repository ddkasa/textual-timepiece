from textual.app import App, ComposeResult
from textual_timepiece.pickers import DateTimeRangePicker
from whenever import ZonedDateTime, SYSTEM_TZ


class DateTimeRangePickerApp(App[None]):
    
    def compose(self) -> ComposeResult:
        now = ZonedDateTime.now(SYSTEM_TZ).to_plain()
        yield (dp := DateTimeRangePicker(now, now.add(hours=14, naive_arithmetic_ok=True)))
        dp.set_reactive(DateTimeRangePicker.expanded, True)


if __name__ == "__main__":
    DateTimeRangePickerApp().run()
