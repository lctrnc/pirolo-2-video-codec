# Contributing to Pirolo 2.0

Contributions are welcome: bug reports, measurements, ports and code.

1. Open an issue first for anything larger than a small fix.
2. The decoder must rebuild exactly the pictures of the encoder. Report size, PSNR and time before and after on at least two clips.
3. Everything that affects decoding must use integer arithmetic, so that x86, ARM and WebAssembly produce the same video.
4. Do not copy code from GPL projects such as x264. Ideas may be described and cited, with their origin and any patent you know of.

## Contributor terms
Pirolo 2.0 is distributed under PolyForm Noncommercial 1.0.0, and the author also offers commercial licenses. By submitting a contribution you state that:

- you wrote it, or have the right to submit it;
- you keep your copyright;
- you grant Andres Sebastian Pirolo a perpetual, worldwide, non-exclusive, royalty-free license to use, modify, distribute and sublicense it, including under commercial terms.

Write "I accept the contributor terms" in your pull request. Contributors are credited in the README.
