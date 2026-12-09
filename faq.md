# Frequently asked questions

## 1. What is crop retention?

It is the fraction of an annotated box's original area inside a crop.

## 2. Why review a crop?

A crop can remove a labeled object or leave only a sliver of its box.

## 3. Who is the report for?

Dataset maintainers choosing crops for object-detection training.

## 4. What does each result contain?

The object ID, visible area, original area, visible fraction and crop-relative box.

## 5. Which language is used?

Python implements rectangle validation and intersection.

## 6. Are image-processing dependencies required?

The tool uses only the Python standard library.

## 7. Which runtime should I use?

Use Python 3.9 or newer.

## 8. How do I install it?

Download the source and run audit.py from the repository folder.

## 9. How do I configure the crop?

Edit the crop rectangle in the JSON input in original image coordinates.

## 10. How do I run the example?

Run python audit.py examples/shelf.json.

## 11. How is the repository organized?

audit.py implements the CLI, examples contains a synthetic shelf layout, and tests contains geometry checks.

## 12. How are visible areas computed?

Intersect each dimension separately and multiply the nonnegative overlap lengths.

## 13. What coordinate convention is expected?

Use integer left, top, right and bottom edges. Right and bottom are exclusive.

## 14. What output is produced?

JSON with an ordered object list and counts for full, partial and outside boxes.

## 15. Can I apply a visibility threshold?

Filter the output by visible_fraction, or compare the integer areas for exact thresholds.

## 16. How does validation behave?

Invalid rectangles or IDs cause exit code 2 before a report is printed.

## 17. Why did touching edges yield zero?

An edge alone has no positive width or height.

## 18. How can I check a transformed box?

Add the crop's left and top offsets to the relative edges and compare with the source intersection.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v.

## 20. How can I contribute?

Add a small fixture with hand-calculated intersections and expected crop coordinates.

## 21. Does it measure actual object pixels?

It measures axis-aligned rectangle area. Segmentation masks require a different calculation.

## 22. Can I use this in a dataset pipeline?

Run once per image and planned crop. Preserve the report with the matching augmentation parameters.

## 23. What could be added next?

A batch importer could compare several crop proposals over an entire dataset.

## 24. Does the image leave my computer?

The tool reads local annotation JSON and never opens or uploads an image.

## 25. Where is the schema explained?

See README.md for field definitions and examples/shelf.json for a complete input.
