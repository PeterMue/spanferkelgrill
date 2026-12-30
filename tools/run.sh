#!/bin/bash
# Regenerates checks, drawings, pictures and guides. See README.md.
set -e
T=$(cd "$(dirname "$0")" && pwd); R=$(dirname "$T"); W=$T/work
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; BLENDER=/Applications/Blender.app/Contents/MacOS/Blender
mkdir -p $W/guide $W/render
fusion() { python3 $T/fusion_run.py "$1" 2>&1 | tail -1 | sed 's/\\n/\n/g'; }   # complete script
part() { cat $T/lib.py $T/pre.py $T/$1 > $W/_run.py; fusion $W/_run.py; }         # script that needs lib.py and pre.py
pdf() { "$CHROME" --headless --disable-gpu --user-data-dir=$W/chrome --no-pdf-header-footer --print-to-pdf="$2" "file://$1" >/dev/null 2>&1; }
for step in "$@"; do echo "== $step"; case $step in
  check) fusion $T/check_clash_housing.py; fusion $T/check_clash_all.py; fusion $T/check_size.py;;
  export) fusion $T/export_model.py; part export_f3d.py; part export_step.py; python3 -I $T/check_private.py $R/cad/spanferkelgrill_v2.f3d;;
  drawings) python3 -B $T/draw.py; pdf $W/drill.html $R/drawings/drill_plan.pdf;;
  views) fusion $T/views.py
    for f in z_motor:drive w_front:front w_rear:rear y_frames:frames z_elec:electrics z_left:handle_left z_right:handle_right z_back:mains_rear z_handle:handle_detail z_foot:foot_detail z_under:underside z_light:light z_light_rear:light_rear z_mid:partition_bearing z_bush:spit_bearing_outside z_bush_in:spit_bearing_inside z_clamp:burner_cradle z_roof:roof; do
      if [ -s $W/${f%%:*}.png ]; then cp $W/${f%%:*}.png $R/cad/views/${f##*:}.png; else echo "missing ${f%%:*}"; fi; done;;
  images) part guide_images.py; part guide_views.py
    [ -x $W/flatten ] || swiftc -o $W/flatten $T/flatten.swift
    mkdir -p $R/cad/views/steps; $W/flatten $R/cad/views/steps $W/guide/cover.png $W/guide/s?.png $W/guide/handle.png $W/guide/light.png $W/guide/view_*.png;;
  render) part export_mesh.py; $BLENDER -b --factory-startup --python-exit-code 1 -P $T/render.py -- 2100 1600 110 $R/cad/views/rendering.jpg 120 forest .42 2>&1 | grep -E 'Error|DONE';;
  guides) cp $R/cad/views/rendering.jpg $W/guide/render.jpg; python3 -B $T/guide_en.py; python3 -B $T/guide_de.py
    pdf $W/guide/guide_en.html $R/Guide_EN.pdf; pdf $W/guide/guide_de.html $R/Guide_DE.pdf;;
  bearings) python3 -B $T/setup_bearings.py; pdf $W/guide/bearings.html $R/cam/Einrichteblatt_Gusslager.pdf;;
  *) echo "unknown step: $step"; exit 1;;
esac; done
