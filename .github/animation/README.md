# Workflow preview

Use Pillow with the bundled renderer to build the synthetic workflow GIF and social preview. From the repository root, run these commands.

```sh
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --out assets/features
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --social assets/social-preview.png
```

The scene shows excerpts from the actual [slide audit](../../examples/slide-audit.md) and [redesign brief](../../examples/redesign-brief.md). The right panel illustrates Oria's published connector workflow from the same synthetic figures. The README builder records hashes for the scene, renderer, GIF, and social preview in `preview-receipt.json`.

See the [asset notes](../../assets/README.md) for image provenance.
