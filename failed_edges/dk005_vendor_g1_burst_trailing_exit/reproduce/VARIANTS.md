# Variants: Vendor-G1 burst breakout

| id | what changed | source |
|---|---|---|
| X{1.5,2.0,2.5}-P{0,15}-E{1,2,3} | prereg burst x pause x exit | existing (prereg) |
| ...-stress | spread x2, latency 1000 ms | existing (prereg stress) |
| X{1,1.5,2,2.5,3,4}-H{30,60,120,300,600,1200}-{follow,fade} | burst size x time stop x direction (TP 0.5 / SL 2.5 $/oz) | new |
| X*-H60-follow-spread{0,0.5,1.5,3} | spread multiplier | new |

132 variant rows = n_trials for DSR. PBO is daily, S=16, 2000 combos.
