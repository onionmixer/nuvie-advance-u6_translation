#!/bin/sh
# 초상을 페이지 이름과 함께 한 장에 모은다. 사용: contact_sheet.sh portraits_dir out_dir
set -e
P="$1"; O="$2"; mkdir -p "$O"
python3 -I -c '
import json,sys
d=json.load(open(sys.argv[1]+"/index.json"))["page_to_file"]
import urllib.parse
for p,f in sorted(d.items(), key=lambda x: int("".join(c for c in x[1] if c.isdigit()) or 0)): print(urllib.parse.unquote(p)+"\t"+f)
' "$P" > "$O/order.tsv"
split -l 48 -d "$O/order.tsv" "$O/part_"
for part in "$O"/part_*; do
  args=""
  while IFS="$(printf '\t')" read -r name f; do args="$args -label $name $P/$f"; done < "$part"
  montage $args -resize 300% -tile 8x -geometry +6+4 -pointsize 13 "$part.png"
done
ls "$O"/*.png
