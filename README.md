# AI Air Pencil

AI Air Pencil is a real-time computer vision application
that allows users to draw in the air using their index finger.

## Technologies

- Python
- OpenCV
- MediaPipe
- NumPy

## Features

- Real-time hand tracking
- Air drawing
- Multiple colors
- Eraser
- Clear canvas
- Save drawing
- Webcam support

## Installation

Create virtual environment:

python -m venv venv

Activate on Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Run:

python main.py

## Keyboard Controls

1 = Pink
2 = Blue
3 = Green
4 = Red
5 = Yellow
6 = White

C = Clear

E = Eraser

S = Save

Q = Quit

ESC = Quit

## Hand Gestures

Index finger up:
Drawing mode

Index + middle fingers up:
Selection mode

No fingers:
Stop drawing

## Output

Saved drawings are stored inside:

output/drawings/