#!/usr/bin/env bash
# All pre-existing source variants, one base batch per strategy (breadth first).
cd ~/failed-edges/lean
for x in mr-weekly:mr fade-0200:fade continuation:cont ict:ict session-breakout:session donchian:donchian; do
  slug=${x%%:*}; sp=${x##*:}
  python3 tools/batch.py $slug specs/${sp}_existing.py jobs=3
done
echo ALL_EXISTING_DONE
