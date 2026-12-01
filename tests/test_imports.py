"""Every module must import against the current Home Assistant."""

import importlib
import sys
from pathlib import Path

import pytest

pytest.importorskip("homeassistant")

sys.path.insert(0, str(Path(__file__).parent.parent))


@pytest.mark.parametrize(
    "module", ["", ".bridge", ".config_flow", ".const", ".image", ".renderer"]
)
def test_module_imports(module):
    importlib.import_module(f"custom_components.niimbridge{module}")
