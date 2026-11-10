#!/usr/bin/env python3
"""Build hero_frames.tres (Godot SpriteFrames) from the Aseprite
sheet JSON. Frame order in the sheet is the rig's ANIM order;
animation speeds/loops mirror tools/art/rig_hero.py ANIM table.
"""
import json
import os
import sys

ANIMS = [
    ("idle", 6, 8, True), ("run", 10, 16, True),
    ("aim_up", 2, 6, True), ("crouch", 4, 6, True),
    ("jump", 3, 12, False), ("shoot", 2, 24, False),
    ("shoot_up", 2, 24, False), ("dodge", 6, 20, False),
    ("shift", 6, 20, False), ("hurt", 2, 12, False),
    ("death", 6, 10, False),
]
SHEET_RES = "res://assets/sprites/hero/hero_sheet.png"


def main(hero_dir):
    with open(os.path.join(hero_dir, "hero_sheet.json")) as fh:
        data = json.load(fh)
    frames = data["frames"]
    total = sum(c for _, c, _, _ in ANIMS)
    assert len(frames) == total, (len(frames), total)
    lines = []
    subs = []
    idx = 0
    anim_chunks = []
    for name, count, fps, loop in ANIMS:
        entries = []
        for _ in range(count):
            fr = frames[idx]["frame"]
            sub_id = "AtlasTexture_%d" % idx
            subs.append(
                '[sub_resource type="AtlasTexture" id="%s"]\n'
                'atlas = ExtResource("1_sheet")\n'
                "region = Rect2(%d, %d, %d, %d)"
                % (sub_id, fr["x"], fr["y"], fr["w"], fr["h"]))
            entries.append(
                '{\n"duration": 1.0,\n"texture": SubResource("%s")\n}'
                % sub_id)
            idx += 1
        anim_chunks.append(
            '{\n"frames": [%s],\n"loop": %s,\n"name": &"%s",\n'
            '"speed": %.1f\n}'
            % (", ".join(entries), "true" if loop else "false",
               name, float(fps)))
    load_steps = 1 + total + 1
    lines.append('[gd_resource type="SpriteFrames" load_steps=%d '
                 'format=3]' % load_steps)
    lines.append("")
    lines.append('[ext_resource type="Texture2D" path="%s" '
                 'id="1_sheet"]' % SHEET_RES)
    lines.append("")
    lines.extend(subs)
    lines.append("")
    lines.append("[resource]")
    lines.append("animations = [%s]" % ", ".join(anim_chunks))
    out = os.path.join(hero_dir, "hero_frames.tres")
    with open(out, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote", out, "| animations:", len(ANIMS), "| frames:", total)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
