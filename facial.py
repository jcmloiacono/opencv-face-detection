"""Detect faces in a user-supplied image using OpenCV's Haar cascade."""

import argparse
from pathlib import Path

import cv2


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Detect faces in an image and display or save the result."
    )
    parser.add_argument("image", type=Path, help="Path to an input image")
    parser.add_argument(
        "--output",
        type=Path,
        help="Save the annotated image instead of opening a window",
    )
    args = parser.parse_args()

    image = cv2.imread(str(args.image))
    if image is None:
        parser.exit(1, f"Could not read the image: {args.image}\n")

    cascade_path = Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml"
    cascade = cv2.CascadeClassifier(str(cascade_path))
    if cascade.empty():
        parser.exit(1, "Could not load OpenCV's face detection cascade.\n")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)
    for x, y, width, height in faces:
        cv2.rectangle(image, (x, y), (x + width, y + height), (0, 255, 0), 2)

    if args.output:
        if not cv2.imwrite(str(args.output), image):
            parser.exit(1, f"Could not save the image: {args.output}\n")
        print(f"Detected {len(faces)} face(s). Result saved to {args.output}")
    else:
        print(f"Detected {len(faces)} face(s). Press any key to close the window.")
        try:
            cv2.imshow("Face detection", image)
            cv2.waitKey(0)
        finally:
            cv2.destroyAllWindows()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
