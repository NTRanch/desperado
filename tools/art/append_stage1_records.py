#!/usr/bin/env python3
"""Appends the art Stage-1 records to assets/ASSET-RECORDS.json
in the file's own discipline (build_records.py freeze(): the
record hash is sha256 of the canonical JSON of the record
without the hash). Existing records are never touched.
Run from the project root.
"""
import hashlib
import json
import os

RUN = "desperado-art-stage1-20261109"
MAKER = {
    "name": "deterministic pixel rig",
    "category": "Image",
    "model": "tools/art/rig_hero.py (desp-sprites@1) + rig2ase@1 "
             "(Aseprite 1.3.18.6)",
    "weights": "n/a",
    "weights_sha256": "n/a",
}
MASTERS = ("identity authority assets/portraits/heir.png; pose "
           "and palette masters generated SFW via the estate "
           "asset factory (Ione, WAI-Illustrious SDXL v170): "
           "sfw-91941dbd3f9a stand seed 417001, sfw-06236cb7974b "
           "stand seed 417002, sfw-155d58254ced run seed 417003, "
           "sfw-496c59d0f269 crouch seed 417004; prompts in the "
           "factory record for run desperado-art-stage1-20261109")


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def freeze(record):
    blob = json.dumps(record, sort_keys=True).encode()
    record["record_hash"] = hashlib.sha256(blob).hexdigest()
    return record


def rec(asset, kind, prompt, recipe):
    return freeze({
        "asset": asset, "kind": kind, "status": "candidate",
        "made_by": MAKER, "seed": None, "prompt": prompt,
        "recipe": recipe, "run": RUN, "sha256": sha256(asset),
    })


def main():
    path = "assets/ASSET-RECORDS.json"
    with open(path) as fh:
        data = json.load(fh)
    have = {r["asset"] for r in data["assets"]}
    new = [
        rec("assets/sprites/hero/hero_sheet.png", "sprite-sheet",
            "49-frame part-rig render of the Adler heir (idle, "
            "run, aim_up, crouch, jump, shoot, shoot_up, dodge, "
            "shift, hurt, death). " + MASTERS,
            "64x64 canvas, fixed 29-colour hero palette, 1px "
            "outline pass, no antialiasing; Aseprite tag/duration "
            "assembly, horizontal sheet export"),
        rec("assets/sprites/hero/hero.aseprite", "sprite-source",
            "tagged frame source of hero_sheet.png (11 tags, "
            "per-frame durations from the rig's ANIM table)",
            "built by rig2ase@1 under isolated HOME/XDG, batch "
            "Lua, OK sentinel checked"),
        rec("assets/sprites/hero/gun_vengeance.png", "sprite",
            "Desperado barrel sprite, Vengeance form (twin "
            "barrels); tip colour is La Forma's form colour",
            "rig-drawn in the hero palette, grip at canvas (4,10)"),
        rec("assets/sprites/hero/gun_truth.png", "sprite",
            "Desperado barrel sprite, Truth form (long rifle); "
            "tip colour is La Forma's form colour",
            "rig-drawn in the hero palette, grip at canvas (4,10)"),
        rec("assets/sprites/hero/gun_freedom.png", "sprite",
            "Desperado barrel sprite, Freedom form (flared "
            "scatter muzzle); tip colour is La Forma's form "
            "colour",
            "rig-drawn in the hero palette, grip at canvas (4,10)"),
        rec("assets/sprites/hero/muzzle.png", "sprite",
            "muzzle flash star, tinted per form at runtime",
            "rig-drawn, FLASH/FLASH_CORE palette entries"),
        rec("assets/sprites/hero/hero_palette.gpl", "palette",
            "the hero palette of docs/art/STYLE.md, exported "
            "from hero.aseprite",
            "Lua Palette:saveAs in the rig2ase@1 batch run"),
    ]
    added = 0
    for r in new:
        if r["asset"] in have:
            print("already recorded:", r["asset"])
            continue
        data["assets"].append(r)
        added += 1
    with open(path, "w") as fh:
        json.dump(data, fh, indent=1)
    print("records added:", added, "| total:", len(data["assets"]))


if __name__ == "__main__":
    main()
