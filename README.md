# PIR: An Experimental Archive Video Codec with Automatic Look-Ahead Cleaning
Andres Sebastian Pirolo, 2027. Version 1.0. DOI: [10.5281/zenodo.25861518](https://doi.org/10.5281/zenodo.25861518)

PIR (Predictive Integer Reconstruction) is a video codec for storage in one C++17 file, written from scratch: slow to encode, small, and faster than real time to decode. Files use the extension `.pir`.

Size needed for the same quality (PSNR-Y), H.264 = 100 MB, lower is better:

| | H.264 | H.265 | PIR | AV1 |
|---|---|---|---|---|
| Seven development clips, mean | 100 | 75 | **57** | 47 |
| Two unseen phone clips, mean | 100 | 62 | **50** | 47 |
| 60-second scene, fast setting | 100 | 74 | **76** | 56 |

H.264 is x264 slow, H.265 is x265 slow, AV1 is SVT-AV1 preset 4. Smaller than H.264 in every test and smaller than H.265 in eight of nine short clips; slightly larger than H.265 in the 60-second scene; behind AV1 in most cases.

## See it
Open `player/PIR_60s.html` in Chrome, on a phone or a computer. The page decodes the 9.78 MB file in your own device and switches to an H.264 version of the same size. It can also open other `.pir` files. Nothing is uploaded.

## Build and run
Linux, any recent g++ or clang++:

    g++ -O3 -march=native -std=c++17 code/pir.cpp -o pir

    ffmpeg -i video.mp4 -pix_fmt yuv420p video.yuv
    ./pir E video.yuv 1920 1080 32 video.pir 24       # width, height, quality, output, frames per second
    ./pir d video.pir decoded.yuv

Quality goes from 0 to 51; lower is better and larger. 30 to 34 suits 1080p. The program works on all cores.

- `RAPIDO=1 ./pir E ...` is the fast setting, used for the 60-second scene. It skips the trial encodings, so files are somewhat larger.
- `SEGUIR=1` resumes an interrupted encoding.
- `./pir d video.pir decoded.yuv` accepts a third argument, `1`, that adds the synthetic noise (single-segment files).

Limits: 8-bit 4:2:0 video only, width and height even, no sound, no rate control. Do not use it for your only copy of a recording.

## Reproduce
- `sample/sintel_60s.pir` decodes to 1440 frames. SHA-256 of the YUV file: a914ea839137ced92975b94da9ff05bffbeaecaee1b9ee2a2cee285487659eee
- `python3 code/table.py` rebuilds Table 4 from the raw measurements in `results/short_clips.csv`.
- `python3 code/check_tables.py` compares the integer tables of the program with the formulas of the paper.
- `code/rd.py` runs the encodings of the short clips, and `code/scene60.sh` those of the scene. Edit the paths at the top. They need ffmpeg with x265 and SVT-AV1, and `g++ -O2 code/x264_reference.cpp -o x4 -lx264`.
- `player/build.py` rebuilds the browser player (`pip install ziglang`), and `node check.js file.pir decoded.yuv` compares it with the C++ decoder.

The two phone clips are private and are not included; their measurements are. The sample is seconds 250 to 309 of *Sintel*, © Blender Foundation, https://durian.blender.org, CC BY 3.0, recompressed.

## Origin of the ideas
Section 5 of the paper lists where each tool comes from. The author reached the idea of coding a group backwards on his own; the restoration table, the light correction and the central picture were suggested by Gemini.

## License
Manuscript, its LaTeX source, tables and figures: CC BY-NC-ND 4.0. Code and data: PolyForm Noncommercial 1.0.0. This is source-available software, not open source. Commercial licenses for the author's work: andrespirolo@gmail.com
