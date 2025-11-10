"""Minimal custom API integration for Home Assistant."""

import logging
from homeassistant.core import HomeAssistant
from homeassistant.components.http import HomeAssistantView
from homeassistant.components.websocket_api.connection import ActiveConnection
from homeassistant.util.json import json_loads

_LOGGER = logging.getLogger(__name__)


class MyAPIExampleView(HomeAssistantView):
    def __init__(self, hass):
        super().__init__()
        self.hass = hass

    url = "/api/myapi"
    name = "api:myapi"
    requires_auth = False

    async def get(self, request):
        msg_data = '{"type":"call_service","domain":"light","service":"turn_on","return_response":false,"service_data":{"entity_id":"light.smart_bulb"},"id":41}'
        # async_handle_str = ActiveConnection.async_handle
        # msg_data = '{"type":"call_service","domain":"light","service":"turn_on","return_response":false,"service_data":{"entity_id":"light.wiz_rgbw_tunable_2f1dfe"},"id":100}'
        command_msg_data = json_loads(msg_data)
        # # async_handle_str(self, command_msg_data)
        # handlers = self.hass.data["websocket_api"]
        # handler_schema = handlers.get("call_service")
        # handler, schema = handler_schema
        # print("step11111111111111111111111111111111111111")
        # handler(self.hass, self, schema(command_msg_data))
        # print("step222222222222222222222222222222222222222")
        # return self.json({"status": "ok", "message": "My custom API works!"})
        # context = connection.context(command_msg_data)
        response = await self.hass.services.async_call(
            domain=command_msg_data["domain"],
            service=command_msg_data["service"],
            service_data=command_msg_data.get("service_data"),
            blocking=True,
            context=None,
            target=None,
            return_response=command_msg_data["return_response"],
        )
        return self.json({"status": "ok", "message": response})


async def async_setup(hass: HomeAssistant, config: dict):
    """Set up the myapi integration and register HTTP view."""
    try:
        hass.http.register_view(MyAPIExampleView(hass))
        _LOGGER.info("✅ myapi: registered /api/myapi")
    except Exception as err:
        _LOGGER.exception("myapi: failed to register view: %s", err)
        return False

    return True
