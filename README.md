# Marker Drawing

A Python project that tracks a visual marker and uses its movement to create drawings on the screen.

## Overview

This project uses a camera to detect a visual marker based on its color and track its position in real time.

The detected position is stored frame by frame, and the recorded points are connected together to create a continuous drawing.

The `block_size` variable controls the size of the area used for detecting the marker. Changing this value can change the style and precision of the drawing.

With a larger `block_size`, the detected areas become larger and the drawing can have more square-shaped and geometric lines.

With a smaller `block_size`, the detected position becomes more precise, allowing the drawing to produce smoother and less block-based lines.

## Requirements

- Python
- OpenCV
- NumPy

## Installation

Install the required libraries:

```bash
pip install opencv-python numpy
```

## Usage

Run the Python file:

```bash
python marker-drawing.py
```

The camera will open and start tracking the visual marker.

Move the marker to draw on the screen.

Press `q` to exit the program.

## Features

- Real-time marker detection
- Marker position tracking
- Continuous drawing based on marker movement
- Adjustable detection block size
- Square-based drawing with larger block sizes
- More precise and smoother drawing with smaller block sizes
- Real-time camera processing

## Customization

You can change the `block_size` value in the Python code:

```python
block_size = 10
```

Changing this value allows you to experiment with different drawing styles and levels of precision.

## Future Improvements

- Adjustable marker color
- Adjustable detection sensitivity
- Drawing color customization
- Saving drawings as image files
- Clearing the drawing without restarting the program
- Improved marker tracking
