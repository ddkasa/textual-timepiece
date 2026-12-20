from textual.app import App, ComposeResult
from textual_timepiece.pickers import DatePicker
from whenever import Date, SYSTEM_TZ


class DatePickerApp(App[None]):
    
    def compose(self) -> ComposeResult:
        yield (dp := DatePicker(Date.today(SYSTEM_TZ)))
        dp.set_reactive(DatePicker.expanded, True)


if __name__ == "__main__":
    DatePickerApp().run()
