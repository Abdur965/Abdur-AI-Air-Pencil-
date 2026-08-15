import cv2
import os
import sys


# ============================================================
# CHECK MEDIAPIPE
# ============================================================

try:
    import mediapipe as mp

    print("MediaPipe version:", mp.__version__)

    if not hasattr(mp, "solutions"):
        print()
        print("=" * 60)
        print("ERROR: MediaPipe 'solutions' API is not available.")
        print("=" * 60)
        print()
        print("Please install the compatible version:")
        print()
        print("python -m pip uninstall mediapipe -y")
        print("python -m pip install mediapipe==0.10.21")
        print()
        sys.exit(1)

except ImportError:
    print("MediaPipe is not installed.")
    print()
    print("Run:")
    print("python -m pip install mediapipe==0.10.21")
    sys.exit(1)


# ============================================================
# PROJECT IMPORTS
# ============================================================

try:

    from src.hand_detector import HandDetector
    from src.air_canvas import AirCanvas
    from src.utils import (
        fingers_up,
        draw_header,
        draw_text
    )

except Exception as error:

    print()
    print("ERROR loading project files:")
    print(error)
    print()

    sys.exit(1)


# ============================================================
# CONFIGURATION
# ============================================================

CAMERA_INDEX = 0

WINDOW_NAME = "AI Air Pencil"

OUTPUT_FOLDER = os.path.join(
    "output",
    "drawings"
)


# ============================================================
# CREATE OUTPUT DIRECTORY SAFELY
# ============================================================

try:

    if os.path.exists(OUTPUT_FOLDER):

        if not os.path.isdir(OUTPUT_FOLDER):

            print(
                f"ERROR: {OUTPUT_FOLDER} exists as a FILE."
            )

            print(
                "Delete that file and create a folder."
            )

            sys.exit(1)

    else:

        os.makedirs(
            OUTPUT_FOLDER,
            exist_ok=True
        )

except Exception as error:

    print(
        "ERROR creating output directory:"
    )

    print(error)

    sys.exit(1)


# ============================================================
# OPEN CAMERA
# ============================================================

print()
print("Opening webcam...")

cap = cv2.VideoCapture(
    CAMERA_INDEX
)


# ============================================================
# CAMERA CHECK
# ============================================================

if not cap.isOpened():

    print()
    print("=" * 60)
    print("ERROR: Cannot access webcam.")
    print("=" * 60)
    print()
    print("Try:")
    print("1. Check that your webcam is connected.")
    print("2. Close other applications using the camera.")
    print("3. Check Windows Camera permissions.")
    print("4. Change CAMERA_INDEX from 0 to 1.")
    print()

    sys.exit(1)


# ============================================================
# CAMERA RESOLUTION
# ============================================================

cap.set(
    cv2.CAP_PROP_FRAME_WIDTH,
    1280
)

cap.set(
    cv2.CAP_PROP_FRAME_HEIGHT,
    720
)


# ============================================================
# HAND DETECTOR
# ============================================================

try:

    detector = HandDetector(
        max_num_hands=1,
        detection_confidence=0.7,
        tracking_confidence=0.7
    )

except Exception as error:

    print()
    print("=" * 60)
    print("ERROR: Cannot initialize hand detector.")
    print("=" * 60)
    print()
    print(error)
    print()
    print("Run:")
    print("python -m pip uninstall mediapipe -y")
    print("python -m pip install mediapipe==0.10.21")
    print()

    cap.release()

    sys.exit(1)


# ============================================================
# CAMERA SIZE
# ============================================================

width = int(
    cap.get(
        cv2.CAP_PROP_FRAME_WIDTH
    )
)

height = int(
    cap.get(
        cv2.CAP_PROP_FRAME_HEIGHT
    )
)


# ============================================================
# FALLBACK RESOLUTION
# ============================================================

if width <= 0:
    width = 1280

if height <= 0:
    height = 720


# ============================================================
# AIR CANVAS
# ============================================================

canvas = AirCanvas(
    width,
    height,
    brush_size=8
)


# ============================================================
# COLORS
# OpenCV uses BGR
# ============================================================

COLORS = {

    "PINK":
        (255, 0, 255),

    "BLUE":
        (255, 0, 0),

    "GREEN":
        (0, 255, 0),

    "RED":
        (0, 0, 255),

    "YELLOW":
        (0, 255, 255),

    "WHITE":
        (255, 255, 255)
}


# ============================================================
# DEFAULT COLOR
# ============================================================

current_color = "PINK"

canvas.set_color(
    COLORS[current_color]
)


# ============================================================
# ERASER
# ============================================================

eraser_mode = False


# ============================================================
# DRAWING NUMBER
# ============================================================

drawing_number = 1


# ============================================================
# START MESSAGE
# ============================================================

print()
print("=" * 60)
print("AI AIR PENCIL")
print("=" * 60)
print()
print("Camera:", CAMERA_INDEX)
print("Resolution:", width, "x", height)
print()
print("CONTROLS")
print("1 = Pink")
print("2 = Blue")
print("3 = Green")
print("4 = Red")
print("5 = Yellow")
print("6 = White")
print("E = Eraser")
print("C = Clear")
print("S = Save")
print("Q = Quit")
print()
print("Index finger = Draw")
print("Index + Middle fingers = Stop drawing")
print()
print("Starting...")
print()


# ============================================================
# MAIN LOOP
# ============================================================

while True:

    # --------------------------------------------------------
    # READ CAMERA
    # --------------------------------------------------------

    success, frame = cap.read()

    if not success:

        print(
            "ERROR: Cannot read camera frame."
        )

        break


    # --------------------------------------------------------
    # MIRROR CAMERA
    # --------------------------------------------------------

    frame = cv2.flip(
        frame,
        1
    )


    # --------------------------------------------------------
    # HAND DETECTION
    # --------------------------------------------------------

    frame = detector.find_hands(
        frame,
        draw=True
    )


    # --------------------------------------------------------
    # GET HAND LANDMARKS
    # --------------------------------------------------------

    landmarks = detector.get_landmarks(
        frame
    )


    # --------------------------------------------------------
    # HAND FOUND
    # --------------------------------------------------------

    if len(landmarks) > 0:

        # Index fingertip
        index_x = landmarks[8][1]
        index_y = landmarks[8][2]


        # ----------------------------------------------------
        # CHECK FINGERS
        # ----------------------------------------------------

        index_up, middle_up = fingers_up(
            landmarks
        )


        # ====================================================
        # DRAW MODE
        # ====================================================

        if index_up and not middle_up:

            # Draw cursor
            cv2.circle(
                frame,
                (index_x, index_y),
                10,
                COLORS[current_color],
                -1
            )


            # ------------------------------------------------
            # ERASER
            # ------------------------------------------------

            if eraser_mode:

                canvas.erase(
                    index_x,
                    index_y
                )


            # ------------------------------------------------
            # PENCIL
            # ------------------------------------------------

            else:

                canvas.draw(
                    index_x,
                    index_y
                )


        # ====================================================
        # SELECT / STOP DRAWING
        # ====================================================

        elif index_up and middle_up:

            canvas.reset_point()

            cv2.circle(
                frame,
                (index_x, index_y),
                15,
                (255, 255, 255),
                2
            )


        # ====================================================
        # NOTHING
        # ====================================================

        else:

            canvas.reset_point()


    # --------------------------------------------------------
    # NO HAND
    # --------------------------------------------------------

    else:

        canvas.reset_point()


    # ============================================================
    # COMBINE CAMERA AND DRAWING
    # ============================================================

    gray_canvas = cv2.cvtColor(
        canvas.canvas,
        cv2.COLOR_BGR2GRAY
    )


    # Create drawing mask
    _, mask = cv2.threshold(
        gray_canvas,
        10,
        255,
        cv2.THRESH_BINARY
    )


    # Inverse mask
    inverse_mask = cv2.bitwise_not(
        mask
    )


    # Camera background
    camera_background = cv2.bitwise_and(
        frame,
        frame,
        mask=inverse_mask
    )


    # Drawing layer
    drawing = cv2.bitwise_and(
        canvas.canvas,
        canvas.canvas,
        mask=mask
    )


    # Combine
    final_frame = cv2.add(
        camera_background,
        drawing
    )


    # ============================================================
    # HEADER
    # ============================================================

    draw_header(
        final_frame
    )


    # ============================================================
    # STATUS
    # ============================================================

    if eraser_mode:

        mode = "ERASER"

    else:

        mode = "PENCIL"


    draw_text(
        final_frame,
        f"Mode: {mode}",
        (1000, 35),
        0.65,
        2
    )


    draw_text(
        final_frame,
        f"Color: {current_color}",
        (1000, 65),
        0.55,
        1
    )


    # ============================================================
    # SHOW WINDOW
    # ============================================================

    cv2.imshow(
        WINDOW_NAME,
        final_frame
    )


    # ============================================================
    # KEYBOARD
    # ============================================================

    key = cv2.waitKey(1) & 0xFF


    # ============================================================
    # QUIT
    # ============================================================

    if key == ord("q") or key == 27:

        break


    # ============================================================
    # CLEAR
    # ============================================================

    elif key == ord("c"):

        canvas.clear()

        print(
            "Canvas cleared."
        )


    # ============================================================
    # SAVE
    # ============================================================

    elif key == ord("s"):

        filename = os.path.join(
            OUTPUT_FOLDER,
            f"drawing_{drawing_number}.png"
        )

        canvas.save(
            filename
        )

        print(
            f"Drawing saved: {filename}"
        )

        drawing_number += 1


    # ============================================================
    # PINK
    # ============================================================

    elif key == ord("1"):

        current_color = "PINK"

        canvas.set_color(
            COLORS[current_color]
        )

        eraser_mode = False

        print("Color: PINK")


    # ============================================================
    # BLUE
    # ============================================================

    elif key == ord("2"):

        current_color = "BLUE"

        canvas.set_color(
            COLORS[current_color]
        )

        eraser_mode = False

        print("Color: BLUE")


    # ============================================================
    # GREEN
    # ============================================================

    elif key == ord("3"):

        current_color = "GREEN"

        canvas.set_color(
            COLORS[current_color]
        )

        eraser_mode = False

        print("Color: GREEN")


    # ============================================================
    # RED
    # ============================================================

    elif key == ord("4"):

        current_color = "RED"

        canvas.set_color(
            COLORS[current_color]
        )

        eraser_mode = False

        print("Color: RED")


    # ============================================================
    # YELLOW
    # ============================================================

    elif key == ord("5"):

        current_color = "YELLOW"

        canvas.set_color(
            COLORS[current_color]
        )

        eraser_mode = False

        print("Color: YELLOW")


    # ============================================================
    # WHITE
    # ============================================================

    elif key == ord("6"):

        current_color = "WHITE"

        canvas.set_color(
            COLORS[current_color]
        )

        eraser_mode = False

        print("Color: WHITE")


    # ============================================================
    # ERASER
    # ============================================================

    elif key == ord("e"):

        eraser_mode = True

        print(
            "Eraser mode enabled."
        )


# ============================================================
# CLEANUP
# ============================================================

print()
print("Closing AI Air Pencil...")

try:
    detector.close()
except:
    pass

cap.release()

cv2.destroyAllWindows()

print("AI Air Pencil stopped.")