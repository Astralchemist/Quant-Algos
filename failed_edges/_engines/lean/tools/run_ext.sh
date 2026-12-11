#!/usr/bin/env bash
cd ~/failed-edges/lean
for x in mr-weekly:mr fade-0200:fade continuation:cont ict:ict session-breakout:session donchian:donchian; do
  slug=${x%%:*}; sp=${x##*:}
  python3 tools/batch.py $slug specs/${sp}_ext.py jobs=3
done
echo ALL_EXT_DONE
