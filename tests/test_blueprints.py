"""Runs the real blueprint files in a real Home Assistant core, with pretend
appliances and speakers and a fake clock.

    pip install pytest-homeassistant-custom-component
    pytest tests
"""

import asyncio
import time
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo

import pytest
from homeassistant.components import automation
from homeassistant.components.blueprint import models
from homeassistant.core import Context
from homeassistant.setup import async_setup_component
from homeassistant.util import yaml as yaml_util
from pytest_homeassistant_custom_component.common import async_fire_time_changed

ROOT = Path(__file__).parent.parent / "blueprints" / "automation"
CLIP = 5  # seconds each pretend clip lasts
SPK = "media_player.kitchen"


class House:
    def __init__(self, hass, freezer, kind):
        self.hass, self.freezer, self.kind = hass, freezer, kind
        self.lines, self.overlap = [], False
        self.audio_ends = 0
        hass.states.async_set(SPK, "idle", {"friendly_name": "Kitchen"})
        hass.services.async_register("media_player", "play_media", self._play)

    def now(self):
        return time.time()

    async def _play(self, call):
        """nest: plays at once. homepod: about 3 seconds late, and the call returns
        straight away. announce: the same, but the call returns when the clip is over."""
        lag = 0.5 if self.kind == "nest" else 3
        self.overlap |= self.now() < self.audio_ends
        self.audio_ends = self.now() + lag + CLIP
        self.lines.append(call.data["media_content_id"].rsplit("/", 1)[1])
        assert call.data["entity_id"] == [SPK]

        def later(secs, state):
            self.hass.loop.call_later(secs, self.hass.states.async_set, SPK, state)

        later(lag, "playing")
        later(lag + CLIP, "idle")
        if self.kind == "announce":
            await asyncio.sleep(lag + CLIP)

    async def run(self, seconds):
        for _ in range(int(seconds * 2)):
            self.freezer.tick(timedelta(seconds=0.5))
            async_fire_time_changed(self.hass)
            for _ in range(40):
                await asyncio.sleep(0)

    def set(self, entity, state, **attrs):
        self.hass.states.async_set(entity, state, attrs)

    async def load(self, file, **inputs):
        data = yaml_util.load_yaml(str(ROOT / file))
        bp = models.Blueprint(data, path=file, expected_domain="automation",
                              schema=automation.config.AUTOMATION_BLUEPRINT_SCHEMA)
        with patch.object(models.DomainBlueprints, "_load_blueprint", return_value=bp):
            assert await async_setup_component(self.hass, "automation", {"automation": {
                "alias": "t", "use_blueprint": {"path": file, "input": {"speakers": [SPK], **inputs}}}})
            await self.hass.async_block_till_done()
        assert self.hass.states.get("automation.t").state == "on"

    def said(self, *starts):
        assert len(self.lines) == len(starts), self.lines
        for line, start in zip(self.lines, starts):
            assert line.startswith(start), self.lines
        assert not self.overlap, "a line cut off the one before it"


@pytest.fixture(params=["nest", "homepod", "announce"])
async def house(hass, freezer, request):
    await hass.config.async_set_time_zone("America/Chicago")
    freezer.move_to(datetime(2026, 12, 16, 14, tzinfo=ZoneInfo("America/Chicago")))
    h = House(hass, freezer, request.param)
    yield h
    await hass.services.async_call("automation", "turn_off", {"entity_id": "automation.t"}, blocking=False)
    await h.run(30)


APPS = {
    "localthings": dict(run="active", stop="idle", none="idle", pre="prewash", dfin="finish", delay="delaywash",
                        wash="aiwash", spin="aispin", weigh="weightsensing", short="07"),
    "smartthings": dict(run="run", stop="stop", none="none", pre="pre_wash", dfin="finished", delay="delay_wash",
                        wash="ai_wash", spin="ai_spin", weigh="weight_sensing", short="pre_blast"),
}


@pytest.fixture(params=APPS)
def app(request):
    return APPS[request.param]


async def dishy(house, app, course="0e"):
    house.set("sensor.m", app["stop"])
    house.set("sensor.j", app["none"])
    house.set("select.c", course)
    house.set("sensor.e", "unknown")
    await house.load("dishy.yaml", machine="sensor.m", job="sensor.j", completion="sensor.e", course="select.c")


async def test_dishy_full_wash(house, app):
    await dishy(house, app)
    house.set("sensor.j", app["pre"])
    house.set("sensor.m", app["run"])
    house.set("sensor.e", (datetime.fromtimestamp(house.now(), ZoneInfo("UTC")) + timedelta(minutes=22)).isoformat())
    await house.run(50)
    house.said()
    await house.run(60)
    house.said("dishy_intro", "dishy_start")
    house.set("sensor.j", "drying")
    await house.run(60)
    house.said("dishy_intro", "dishy_start")
    await house.run(15 * 60)
    house.said("dishy_intro", "dishy_start", "dishy_door")
    house.set("sensor.j", "finish")
    await house.run(40)
    house.said("dishy_intro", "dishy_start", "dishy_door", "dishy_end")


async def test_dishy_short_cycle_and_cancel(house, app):
    await dishy(house, app, app["short"])
    house.set("sensor.m", app["run"])
    await house.run(100)
    house.said()
    house.set("sensor.m", app["stop"])
    house.set("select.c", "0e")
    house.set("sensor.m", app["run"])
    house.set("sensor.j", "wash")
    await house.run(120)
    house.set("sensor.j", app["none"])
    house.set("sensor.m", app["stop"])
    await house.run(60)
    house.said("dishy_intro", "dishy_start")


@pytest.mark.parametrize("named", [True, False])
async def test_dishy_pre_wash_named_late_or_never(house, app, named):
    await dishy(house, app)
    house.set("sensor.j", app["pre"])
    house.set("sensor.m", app["run"])
    if not named:
        house.set("sensor.e", (datetime.fromtimestamp(house.now(), ZoneInfo("UTC")) + timedelta(minutes=11)).isoformat())
    await house.run(26)
    if named:
        house.set("select.c", app["short"])
    await house.run(100)
    house.set("sensor.e", "unknown")
    house.set("sensor.j", "finish")
    await house.run(40)
    house.said()


@pytest.mark.parametrize("ran_out", [True, False])
async def test_dishy_door_opened_early_and_at_the_end(house, app, ran_out):
    def left(minutes):
        house.set("sensor.e", (datetime.fromtimestamp(house.now(), ZoneInfo("UTC")) + timedelta(minutes=minutes)).isoformat())

    await dishy(house, app)
    house.set("sensor.j", app["pre"])
    house.set("sensor.m", app["run"])
    left(140)
    await house.run(19)
    house.set("sensor.m", "pause")
    await house.run(3)
    house.set("sensor.m", app["run"])
    await house.run(110)
    house.said("dishy_intro", "dishy_start")
    house.set("sensor.j", "drying")
    left(6)
    await house.run((8 if ran_out else 3) * 60)
    house.said("dishy_intro", "dishy_start", "dishy_door")
    house.set("sensor.m", app["stop"])  # it never reports "finish"
    house.set("sensor.j", app["none"])
    house.set("sensor.e", "unknown")
    await house.run(60)
    house.said("dishy_intro", "dishy_start", "dishy_door", *(["dishy_end"] if ran_out else []))


async def laundry(house, app, **more):
    for e in ("wm", "dm"):
        house.set(f"sensor.{e}", app["stop"])
    for e in ("wj", "dj"):
        house.set(f"sensor.{e}", app["none"])
    await house.load("washford_drysdale.yaml", washer_machine="sensor.wm", washer_job="sensor.wj",
                     dryer_machine="sensor.dm", dryer_job="sensor.dj", **more)


async def test_laundry_day(house, app):
    house.set("select.t", "cold")
    await laundry(house, app, water_temp="select.t")
    house.set("sensor.wm", app["run"])
    house.set("sensor.wj", app["weigh"])
    await house.run(60)
    expected = ["washford_start", "washford_cold"]
    house.said(*expected)
    for job, line in ((app["wash"], "washford_wash"), ("rinse", None), (app["spin"], "washford_spin")):
        house.set("sensor.wj", job)
        await house.run(60)
        expected += [line] if line else []
        house.said(*expected)
    await house.run(100 * 60)  # a long wash, so only the finish is recent
    house.set("sensor.wj", "finish")  # the machine state stays on "running"
    await house.run(120)
    house.set("sensor.dm", app["run"])
    house.set("sensor.dj", "drying")
    await house.run(60)
    expected += ["washford_end", "duo_handoff"]
    house.said(*expected)
    house.set("sensor.wj", app["weigh"])  # second load, the washer was never turned off
    await house.run(60)
    expected += ["duo_both"]
    house.said(*expected)
    for job, line in (("cooling", "drysdale_cool"), (app["dfin"], "drysdale_end")):
        house.set("sensor.dj", job)
        await house.run(40)
        expected.append(line)
        house.said(*expected)


async def test_cleaning_the_washer_is_not_laundry(house):
    app = APPS["localthings"]
    await laundry(house, app)
    house.set("sensor.wm", app["run"])
    house.set("sensor.wj", "drumcleaning")
    await house.run(60)
    house.set("sensor.wm", "pause")
    await house.run(30)
    house.set("sensor.wm", app["run"])
    await house.run(30)
    house.set("sensor.dm", app["run"])  # a dryer load meanwhile has nobody to flirt with
    house.set("sensor.dj", "drying")
    await house.run(60)
    house.said("drysdale_start")
    house.set("sensor.wj", "finish")
    await house.run(60)
    house.said("drysdale_start")
    house.set("sensor.wj", app["weigh"])  # real laundry right after it
    await house.run(60)
    house.set("sensor.wj", "rinse")
    house.set("sensor.wj", "finish")
    await house.run(60)
    house.said("drysdale_start", "duo_both", "washford_end")


async def test_washer_reconnecting_is_not_a_finish(house, app):
    await laundry(house, app)
    house.set("sensor.wj", "unavailable")
    house.set("sensor.wj", "finish")
    await house.run(60)
    house.said()


async def test_delayed_start(house, app):
    house.set("number.d", "0")
    await laundry(house, app, delay_end="number.d")
    house.set("number.d", "3")
    house.set("sensor.wj", app["weigh"])
    house.set("sensor.wm", app["run"])
    await house.run(60)
    house.said("washford_delay")
    house.set("sensor.wj", app["delay"])
    await house.run(3600)
    house.said("washford_delay")
    house.set("sensor.wj", app["weigh"])
    await house.run(60)
    house.said("washford_delay", "washford_start")


async def test_wrinkle_sensor(house):
    house.set("binary_sensor.w", "off")
    await laundry(house, APPS["localthings"], wrinkle_sensor="binary_sensor.w")
    house.set("binary_sensor.w", "on")
    await house.run(30)
    house.said("drysdale_wrinkle")


AIR = {"words": ("good", "very_poor", "normal"), "numbers": ("1", "4", "2")}


@pytest.mark.parametrize("kind", AIR)
@pytest.mark.parametrize("fan,nudge", [("on", False), ("off", False), ("off", True)])
async def test_hector_air(house, kind, fan, nudge):
    good, bad, okay = AIR[kind]
    house.set("fan.h", fan)
    house.set("sensor.a", good)
    await house.load("hector.yaml", fan="fan.h", air_quality="sensor.a", nudge_on=nudge)
    house.set("sensor.a", bad)
    await house.run(90)
    first = [] if fan == "off" and not nudge else ["hector_air" if fan == "on" else "hector_nudge"]
    house.said(*first)
    house.set("sensor.a", okay)
    await house.run(11 * 60)
    assert len(house.lines) == 2 * len(first)


async def test_airyn_quiet_when_off(house):
    house.set("climate.t", "heat", current_humidity=40)
    await house.load("airyn.yaml", thermostat="climate.t")
    house.set("climate.t", "cool", current_humidity=40)
    await house.run(30)
    house.said("airyn_mode")
    house.set("climate.t", "off", current_humidity=20)
    await house.run(32 * 60)
    house.said("airyn_mode")


async def homekit(house, light, service, value, new, instant=False, **attrs):
    """What HomeKit Bridge does: fire the event, then call the service with the same context.
    Most lights take a moment to answer, a few change at once."""
    ctx = Context()
    house.hass.bus.async_fire("homekit_state_change", {
        "entity_id": light, "display_name": "Lamp", "service": service, "value": value}, context=ctx)
    if not instant:
        await house.run(0.5)
    house.hass.states.async_set(light, new, attrs, context=ctx)
    await house.run(45)


@pytest.mark.parametrize("who", ["apple", "people", "voice", "everything"])
async def test_lux_and_siri(house, who):
    house.set("light.a", "off")
    house.set("light.other", "off")
    await house.load("lux.yaml", lights=["light.a"], who=who, fallback_speakers=[SPK])
    await homekit(house, "light.other", "turn_on", "Set state to 1", "on", brightness=100)
    house.said()
    await homekit(house, "light.a", "turn_on", "Set state to 1", "on", brightness=51)
    await homekit(house, "light.a", "turn_on", "brightness at 90%", "on", brightness=230)
    await homekit(house, "light.a", "turn_on", "brightness at 20%", "on", brightness=51)
    await homekit(house, "light.a", "turn_off", "Set state to 0", "off")
    if who == "voice":
        house.said()
    else:
        house.said("lux_on", "lux_on", "lux_off", "lux_off")


async def test_lux_wall_switch_is_ignored_and_costs_nothing(house):
    house.set("light.a", "off")
    await house.load("lux.yaml", lights=["light.a"], who="apple", fallback_speakers=[SPK])
    house.set("light.a", "on", brightness=100)
    await house.run(2)
    house.said()
    await homekit(house, "light.a", "turn_off", "Set state to 0", "off")
    house.said("lux_off")


async def test_lux_and_siri_with_an_instant_light(house):
    house.set("light.a", "off")
    await house.load("lux.yaml", lights=["light.a"], who="apple", fallback_speakers=[SPK])
    await homekit(house, "light.a", "turn_on", "Set state to 1", "on", instant=True, brightness=51)
    await homekit(house, "light.a", "turn_off", "Set state to 0", "off", instant=True)
    house.said("lux_on", "lux_off")
    await homekit(house, "light.a", "turn_off", "Set state to 0", "off", instant=True)
    house.said("lux_on", "lux_off")


async def test_lux_ignores_siri_when_only_voice_ids_count(house):
    house.set("light.a", "off")
    await house.load("lux.yaml", lights=["light.a"], who="voice", voice_user="abc", fallback_speakers=[SPK])
    await homekit(house, "light.a", "turn_on", "Set state to 1", "on")
    house.hass.states.async_set("light.a", "off", context=Context(user_id="abc"))
    await house.run(30)
    house.said("lux_off")
