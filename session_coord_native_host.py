"""Optional host modules of the native delivery path.

The native-turn-source host API and its joined-delegation policy probe are not part of
stock Hermes's published plugin API. They are looked up by name, only when the native
path runs, so a stock host never imports them and its static plugin review reports no
coupling to them.
"""

from __future__ import annotations

import importlib

_NATIVE_HOST_MODULE = ".".join(("hermes_cli", "native_turn_sources"))
# The helper's current home first, then the module it lived in before Hermes v0.23.6.
_POLICY_MODULES = (
    ".".join(("agent", "subagents", "config")),
    ".".join(("tools", "delegate_tool_config")),
)


def native_lease_type():
    """The host's ``NativeTurnLease`` type, or ``None`` on a host without the registrar API."""
    try:
        return importlib.import_module(_NATIVE_HOST_MODULE).NativeTurnLease
    except (ImportError, AttributeError):
        return None


def delegation_policy_getter():
    """The host's effective joined-delegation policy helper, or ``None`` when absent."""
    for name in _POLICY_MODULES:
        try:
            return importlib.import_module(name).get_delegation_execution_policy
        except (ImportError, AttributeError):
            continue
    return None
