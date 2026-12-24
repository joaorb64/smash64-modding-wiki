# Usage: flatpak run org.blender.Blender /abs/path/model.blend --python /abs/path/tools/blender_shot.py -- /abs/out.png
# Absolute paths only (flatpak). Waits 6s, saves the whole Blender window, quits.
import bpy, sys
out = sys.argv[sys.argv.index('--')+1]
def go():
    win = bpy.context.window_manager.windows[0]
    for area in win.screen.areas:
        if area.type == 'VIEW_3D':
            with bpy.context.temp_override(window=win, area=area, region=area.regions[-1]):
                bpy.ops.screen.screenshot(filepath=out)
    bpy.ops.wm.quit_blender()
    return None
bpy.app.timers.register(go, first_interval=6)
