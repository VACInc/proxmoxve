"""Regression checks for task sensor attributes."""

import json
from types import SimpleNamespace

from homeassistant.helpers.typing import UNDEFINED

from custom_components.proxmoxve.sensor import ProxmoxSensorEntity


def task_attributes(recent, latest):
    """Read just the property, without connecting to a server."""
    entity = SimpleNamespace(
        entity_description=SimpleNamespace(
            extra_attrs=["recent_failures", "last_failure_time"]
        ),
        coordinator=SimpleNamespace(
            data=SimpleNamespace(recent_failures=recent, last_failure_time=latest)
        ),
    )
    return ProxmoxSensorEntity.extra_state_attributes.fget(entity)


def test_no_failures_are_json_serializable():
    """An empty task history must not break the state endpoint."""
    assert json.loads(json.dumps(task_attributes(UNDEFINED, UNDEFINED))) == {}


def test_present_task_details_survive():
    """Only omit the undefined attribute, preserving valid empty and zero values."""
    assert task_attributes([], UNDEFINED) == {"recent_failures": []}
    assert task_attributes(UNDEFINED, 0) == {"last_failure_time": 0}
    failures = [{"endtime": 42}]
    assert task_attributes(failures, 42) == {
        "recent_failures": failures,
        "last_failure_time": 42,
    }
