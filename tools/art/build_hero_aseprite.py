#!/usr/bin/env python3
"""rig2ase@1 (driver): hero frames -> hero.aseprite (+ tags,
durations, palette .gpl) via Aseprite batch Lua, then the sheet
export (ase2sheet shape). Run record printed at the end.

Isolation: HOME and XDG_CONFIG_HOME are set to a fresh temp dir
for every Aseprite run (tiger-style-aseprite isolation rule);
the Owner's curated config is never touched.
"""
import json
import os
import subprocess
import sys
import tempfile

ANIMS = [
    ("idle", 6, 8), ("run", 10, 16), ("aim_up", 2, 6),
    ("crouch", 4, 6), ("jump", 3, 12), ("shoot", 2, 24),
    ("shoot_up", 2, 24), ("dodge", 6, 20), ("shift", 6, 20),
    ("hurt", 2, 12), ("death", 6, 10),
]
ASEPRITE = "/usr/bin/aseprite"
TIMEOUT_S = 120


def run_ase(args, iso):
    env = dict(os.environ)
    env["HOME"] = iso
    env["XDG_CONFIG_HOME"] = os.path.join(iso, "xdg")
    os.makedirs(env["XDG_CONFIG_HOME"], exist_ok=True)
    proc = subprocess.run([ASEPRITE] + args, env=env,
                          capture_output=True, text=True,
                          timeout=TIMEOUT_S)
    return proc


def main(hero_dir, lua_path):
    frames_dir = os.path.join(hero_dir, "frames")
    lines = []
    for anim, count, fps in ANIMS:
        dur_ms = round(1000 / fps)
        for i in range(count):
            path = os.path.join(frames_dir, "%s_%02d.png" % (anim, i))
            if not os.path.exists(path):
                print("MISSING FRAME:", path, file=sys.stderr)
                return 1
            lines.append("%s\t%s\t%d" % (anim, path, dur_ms))
    iso = tempfile.mkdtemp(prefix="rig2ase-iso-")
    manifest = os.path.join(iso, "manifest.tsv")
    with open(manifest, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    out_ase = os.path.join(hero_dir, "hero.aseprite")
    out_gpl = os.path.join(hero_dir, "hero_palette.gpl")
    proc = run_ase(["-b",
                    "--script-param", "manifest=" + manifest,
                    "--script-param", "out_ase=" + out_ase,
                    "--script-param", "out_gpl=" + out_gpl,
                    "--script", lua_path], iso)
    if proc.returncode != 0 or ("OK " + out_ase) not in proc.stdout:
        print("ASE BUILD FAILED rc=%d" % proc.returncode,
              file=sys.stderr)
        print(proc.stdout[-2000:], file=sys.stderr)
        print(proc.stderr[-2000:], file=sys.stderr)
        return 1
    print("aseprite:", proc.stdout.strip().splitlines()[-1])
    # sheet export
    out_png = os.path.join(hero_dir, "hero_sheet.png")
    out_json = os.path.join(hero_dir, "hero_sheet.json")
    proc = run_ase(["-b", out_ase, "--sheet", out_png,
                    "--data", out_json, "--format", "json-array",
                    "--sheet-type", "horizontal"], iso)
    if proc.returncode != 0 or not os.path.exists(out_png):
        print("SHEET EXPORT FAILED rc=%d" % proc.returncode,
              file=sys.stderr)
        print(proc.stderr[-2000:], file=sys.stderr)
        return 1
    with open(out_json) as fh:
        data = json.load(fh)
    print("sheet frames:", len(data["frames"]),
          "| image:", data["meta"]["size"])
    print("run record: converter=rig2ase@1 aseprite=1.3.18.6-dev "
          "isolation=%s rc=0 sentinel=OK" % iso)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
