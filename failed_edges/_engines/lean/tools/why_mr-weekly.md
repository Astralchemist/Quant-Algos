## Strategy notes
- Our sim here is `mr_engine.trades` with `slip=0`, using the Dukascopy observed spread for the 16 holdout pairs and the file's `spread` field (IC 2026 median by minute) for the 3 seen pairs.
- The prereg's own run (`mp_holdout.out`) used the IC spread table plus 0.15 pip slippage, so its -0.046 R (V1) is not the same cost line. Its "Dukascopy raw spread" descriptive line (-0.067 R, which includes 0.15 pip/side slippage) is the closest source figure to our obs run (-0.062 R without slippage).
- The prereg text says "exit when |z| <= 0.1", but the code exits when z crosses to +0.1 (long) or -0.1 (short) (`scan.py:199`). The code rule is ported.
- `follow` variants exit when z returns to within `exitz` of the mean. That is an extension with no source equivalent.
