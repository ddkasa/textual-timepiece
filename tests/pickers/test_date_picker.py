from __future__ import annotations

import asyncio
from typing import TYPE_CHECKING

import pytest
from whenever import Date
from whenever import ItemizedDateDelta

from textual_timepiece.pickers import DateInput
from textual_timepiece.pickers import DatePicker
from textual_timepiece.pickers import DateSelect

if TYPE_CHECKING:
    from textual.pilot import Pilot


@pytest.fixture
def date_app(create_app):
    return create_app(DatePicker)


@pytest.mark.unit
async def test_picker_dialog(date_app):
    async with date_app.run_test() as pilot:
        date_app.action_focus_next()

        await pilot.press("shift+enter")
        assert date_app.query_one(DatePicker).expanded

        await pilot.press("shift+enter")
        assert not date_app.query_one(DatePicker).expanded


@pytest.mark.snapshot
def test_date_dialog(date_app, snap_compare, freeze_time):
    async def run_before(pilot: Pilot):
        date_app.action_focus_next()
        date_app.widget.query_one("#target-default").press()
        await pilot.press("shift+enter")

    assert snap_compare(date_app, run_before=run_before)


@pytest.mark.snapshot
def test_mini_date_dialog(date_app, snap_compare, freeze_time):
    async def run_before(pilot: Pilot):
        date_app.widget.add_class("mini")
        date_app.action_focus_next()
        date_app.widget.query_one("#target-default").press()
        await pilot.press("shift+enter")

    assert snap_compare(date_app, run_before=run_before)


@pytest.mark.snapshot
def test_date_dialog_range(create_app, snap_compare, freeze_time):
    date_app = create_app(
        DatePicker(freeze_time, date_range=ItemizedDateDelta(weeks=2))
    )

    async def run_before(pilot: Pilot):
        date_app.action_focus_next()
        await pilot.press("shift+enter")

    assert snap_compare(date_app, run_before=run_before)


@pytest.mark.unit
async def test_target_today(date_app, freeze_time) -> None:
    async with date_app.run_test():
        date_app.widget.query_one("#target-default").press()
        await asyncio.sleep(0.1)
        assert date_app.widget.date == freeze_time


@pytest.mark.unit
async def test_keyboard_dialog_navigaton(date_app, freeze_time) -> None:
    async with date_app.run_test() as pilot:
        date_app.widget.focus().query_one("#target-default").press()
        await pilot.press(
            "shift+enter",
            "right",
            "enter",
            "enter",
            "right",
            "right",
            "enter",
            "down",
            "enter",
            "enter",
            "enter",
        )

        assert date_app.widget.date == Date(2032, 3, 3)


@pytest.mark.unit
async def test_spinbox_features(date_app, freeze_time) -> None:
    async with date_app.run_test() as pilot:
        date_app.widget.query_one("#target-default").focus()

        await pilot.press("enter", "left", "left", "up")
        assert date_app.widget.date == Date(2025, 2, 7)

        await pilot.press("enter", "left", "left", "up")
        assert date_app.widget.date == Date(2025, 3, 7)

        await pilot.press("enter", "left", "left", "down")
        assert date_app.widget.date == Date(2024, 3, 7)


@pytest.mark.unit
async def test_clear_action(date_app) -> None:
    async with date_app.run_test() as pilot:
        date_app.widget.query_one("#target-default").focus()
        await pilot.press("enter", "ctrl+shift+d")
        assert date_app.widget.value is None


@pytest.mark.unit
async def test_date_range(date_app, freeze_time) -> None:
    async with date_app.run_test() as pilot:
        date_app.widget.query_one("#target-default").focus()
        select = date_app.widget.overlay.date_select
        await pilot.press("enter")
        select.date_range = ItemizedDateDelta(days=5)
        assert date_app.widget.date == freeze_time
        assert select.end_date == Date(2025, 2, 11)


@pytest.mark.unit
async def test_date_dialog_hotkeys(date_app, freeze_time):
    async with date_app.run_test() as pilot:
        date_app.widget.query_one("#target-default").focus()
        select = date_app.widget.overlay.date_select
        select.date_range = ItemizedDateDelta(days=5)

        # NOTE: Test Default
        await pilot.press("ctrl+t")
        assert date_app.widget.date == freeze_time
        assert select.end_date == Date(2025, 2, 11)

        # NOTE: Test Clear
        await pilot.press("ctrl+shift+d")
        assert date_app.widget.date is None


@pytest.mark.unit
async def test_date_dialog_edge_cases(date_app, freeze_time):
    async with date_app.run_test() as pilot:
        date_app.widget.focus()
        select = date_app.widget.overlay.date_select
        select.post_message(DateSelect.StartChanged(select, Date.MIN))
        await pilot.pause()
        assert date_app.widget.date == Date.MIN

        select.post_message(DateSelect.StartChanged(select, Date.MAX))
        await pilot.pause()
        assert date_app.widget.date == Date.MAX


@pytest.mark.unit
@pytest.mark.parametrize(
    ("keys", "expected"),
    [
        ("20260226", Date(2026, 2, 26)),
        ("20261130", Date(2026, 11, 30)),
        ("20260301", Date(2026, 3, 1)),
        ("20260915", Date(2026, 9, 15)),
        ("20261231", Date(2026, 12, 31)),
    ],
)
async def test_typed_date(date_app, keys, expected):
    async with date_app.run_test() as pilot:
        date_input = date_app.widget.query_one(DateInput)
        date_input.focus()
        await pilot.press(*keys)
        await pilot.pause()
        assert date_input.value == str(expected)
        assert date_app.widget.date == expected


@pytest.mark.unit
@pytest.mark.parametrize(
    ("keys", "expected"),
    [
        # NOTE: Month 00, day 4x and day 32 are rejected.
        ("20260014321", Date(2026, 1, 31)),
        # NOTE: Month 13 and day 00 are rejected.
        ("2026132009", Date(2026, 12, 9)),
    ],
)
async def test_typed_date_filter(date_app, keys, expected):
    async with date_app.run_test() as pilot:
        date_app.widget.query_one(DateInput).focus()
        await pilot.press(*keys)
        await pilot.pause()
        assert date_app.widget.date == expected
