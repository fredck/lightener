"""Tests for the diagnostics platform."""

from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.lightener.diagnostics import async_get_config_entry_diagnostics


async def test_diagnostics_returns_title_data_and_options(hass: HomeAssistant):
    """Ensure diagnostics expose the title, the curves in data and the options."""

    config_entry = MockConfigEntry(
        domain="lightener",
        title="Living Room",
        data={
            "friendly_name": "Living Room",
            "entities": {
                "light.test1": {"brightness": {"33": "1", "100": "30"}},
                "light.test2": {},
            },
        },
        options={"some_option": "some_value"},
    )

    diagnostics = await async_get_config_entry_diagnostics(hass, config_entry)

    assert diagnostics == {
        "title": "Living Room",
        "data": {
            "friendly_name": "Living Room",
            "entities": {
                "light.test1": {"brightness": {"33": "1", "100": "30"}},
                "light.test2": {},
            },
        },
        "options": {"some_option": "some_value"},
    }


async def test_diagnostics_returns_empty_options(hass: HomeAssistant):
    """Ensure diagnostics return empty options and an empty curve as they are."""

    config_entry = MockConfigEntry(
        domain="lightener",
        title="Empty Options",
        data={"friendly_name": "Empty Options", "entities": {"light.test1": {}}},
    )

    diagnostics = await async_get_config_entry_diagnostics(hass, config_entry)

    assert diagnostics["options"] == {}
    assert diagnostics["data"]["entities"] == {"light.test1": {}}
