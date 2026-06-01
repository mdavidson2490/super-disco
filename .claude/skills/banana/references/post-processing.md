# Post-Processing Pipeline Reference

## Prerequisites

Check availability before use:
```bash
magick --version       # ImageMagick 7
convert --version      # ImageMagick 6
ffmpeg -version        # FFmpeg
```

Install ImageMagick: `brew install imagemagick` / `sudo apt install imagemagick`

---

## Platform-Specific Resizing

```bash
# Instagram square (1:1)
magick input.png -resize 1080x1080^ -gravity center -extent 1080x1080 instagram.png

# Twitter/X header
magick input.png -resize 1500x500^ -gravity center -extent 1500x500 twitter-header.png

# YouTube thumbnail
magick input.png -resize 1280x720^ -gravity center -extent 1280x720 youtube-thumb.png

# LinkedIn banner
magick input.png -resize 1584x396^ -gravity center -extent 1584x396 linkedin-banner.png

# Favicon set
magick input.png -resize 32x32 favicon-32.png
magick input.png -resize 16x16 favicon-16.png
```

---

## Background Removal

```bash
# Remove white/solid background (fuzzy match)
magick input.png -fuzz 10% -transparent white output-transparent.png

# Clean edges after removal
magick input.png -fuzz 10% -transparent white -morphology Erode Disk:1 output-clean.png
```

---

## Format Conversion

```bash
# PNG → WebP
magick input.png -quality 85 output.webp

# PNG → JPEG (with white background for transparency)
magick input.png -background white -flatten -quality 92 output.jpg

# PNG → AVIF
magick input.png -quality 80 output.avif

# PNG → SVG (logo tracing)
potrace input.bmp output.svg  # requires potrace
```

---

## Color Adjustments

```bash
# Enhance contrast
magick input.png -brightness-contrast 0x15 output.png

# Warm tone
magick input.png -color-matrix "1.1 0 0 0 0 0 1.0 0 0 0 0 0 0.9 0 0 0 0 0 1 0 0 0 0 0 1" warm.png

# Cool tone
magick input.png -color-matrix "0.9 0 0 0 0 0 1.0 0 0 0 0 0 1.1 0 0 0 0 0 1 0 0 0 0 0 1" cool.png

# Grayscale
magick input.png -colorspace Gray output-bw.png

# Sepia
magick input.png -colorspace Gray -sepia-tone 80% output-sepia.png
```

---

## Compositing

```bash
# Add watermark (bottom-right, 20% opacity)
magick input.png watermark.png -gravity SouthEast -geometry +10+10 -composite -alpha set -channel Alpha -evaluate multiply 0.2 output.png

# Side-by-side comparison
magick +append before.png after.png comparison.png

# Vertical stack
magick -append top.png bottom.png stacked.png

# Add border
magick input.png -bordercolor white -border 20x20 bordered.png

# Rounded corners
magick input.png \( +clone -alpha extract -draw "fill black polygon 0,0 0,15 15,0 fill white circle 15,15 15,0" \( +clone -flip \) -compose Multiply -composite \( +clone -flop \) -compose Multiply -composite \) -alpha off -compose CopyOpacity -composite output-rounded.png
```

---

## Batch Processing

```bash
# Resize all PNGs in directory
for f in *.png; do magick "$f" -resize 1080x1080^ -gravity center -extent 1080x1080 "resized_$f"; done

# Convert all PNGs to WebP
for f in *.png; do magick "$f" -quality 85 "${f%.png}.webp"; done
```

---

## Animation

```bash
# Create GIF from frames
magick -delay 10 -loop 0 frame*.png animation.gif

# Create MP4 from image sequence
ffmpeg -framerate 24 -pattern_type glob -i 'frame*.png' -c:v libx264 -pix_fmt yuv420p output.mp4
```

---

## Green Screen / Transparent Background Workaround

Gemini doesn't support transparent PNG output directly. Workaround:

1. Prompt: *"[subject] on a solid bright green (#00FF00) background, no shadows touching the background"*
2. Generate image
3. Remove green: `magick input.png -fuzz 5% -transparent "#00FF00" output.png`
4. Clean edges: `magick output.png -morphology Erode Disk:1 output-clean.png`

---

## Quality Assessment

```bash
# Check dimensions and file size
magick identify -verbose input.png | grep -E "Geometry|Filesize"

# Quick dimensions
magick identify input.png

# File size
ls -lh input.png
```

---

## 4K Note

Generate at native 4K when possible rather than upscaling from lower resolutions — Gemini's 4K output is always higher quality than upscaled 1K.
