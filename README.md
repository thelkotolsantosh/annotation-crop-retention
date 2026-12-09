# Annotation Crop Retention

Preview a crop's effect on bounding boxes before generating object-detection training examples. This offline CLI identifies clipped and dropped objects and returns box coordinates relative to the cropped image.

## Quick start

Download the source and run from the repository root with Python 3.9 or newer. No third-party packages are required.

    python audit.py examples/shelf.json
    python -m unittest discover -s tests -v

The sample keeps the carton, retains half the label and drops the tag. The visible label moves to [0, 10, 10, 20] in the cropped image.

## Input and output

Provide one UTF-8 JSON object with positive integer width and height, a crop rectangle, and an objects list. Each entry has a unique string id and a box. All rectangles use absolute integer pixel edges [left, top, right, bottom] in the original image, with exclusive right and bottom edges. Rectangles must have positive area and fit inside the image.

The JSON report preserves input object order. A fully excluded object has a null crop_box. Use original_area and visible_area for exact threshold comparisons. For rotated boxes, segmentation masks or resized output, additional geometry is required. Invalid input exits with status 2. See [FAQ](faq.md).
