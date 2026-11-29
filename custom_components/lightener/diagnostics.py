"""Diagnostics support for Lightener."""

from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, config_entry: ConfigEntry
) -> dict[str, Any]:
    """Return the title, data and options, which hold every light's brightness curve."""

    return {
        "title": config_entry.title,
        "data": dict(config_entry.data),
        "options": dict(config_entry.options),
    }
