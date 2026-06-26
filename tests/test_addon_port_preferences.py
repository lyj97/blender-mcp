from pathlib import Path


ADDON = Path(__file__).resolve().parents[1] / "addon.py"


def test_port_is_persisted_in_addon_preferences():
    source = ADDON.read_text(encoding="utf-8")

    preferences_start = source.index("class BLENDERMCP_AddonPreferences")
    panel_start = source.index("# Blender UI Panel")
    preferences_source = source[preferences_start:panel_start]

    assert "blendermcp_port: IntProperty" in preferences_source
    assert 'name="Port"' in preferences_source
    assert "default=9877" in preferences_source


def test_port_ui_and_server_start_use_addon_preferences_not_scene():
    source = ADDON.read_text(encoding="utf-8")

    panel_start = source.index("class BLENDERMCP_PT_Panel")
    start_operator_start = source.index("class BLENDERMCP_OT_StartServer")
    panel_source = source[panel_start:start_operator_start]

    assert 'layout.prop(prefs, "blendermcp_port")' in panel_source
    assert 'layout.prop(scene, "blendermcp_port")' not in panel_source
    assert "scene.blendermcp_port" not in source
    assert "bpy.types.Scene.blendermcp_port" not in source
