# Code-drawn Biomedical AI banner

The published banner is `assets/header-biomedical.svg`.

Its source is `tools/generate_header.py`; regenerate it with:

```sh
python3 tools/generate_header.py
```

The header uses a projected Möbius manifold, SVG paths, gradients, molecular nodes and CSS animation. There are no embedded PNG/JPEG files, external images, fonts, JavaScript or third-party runtime dependencies. It respects `prefers-reduced-motion`.

Edit the projection, palette, mesh density, node coordinates, text and motion directly in the generator.
