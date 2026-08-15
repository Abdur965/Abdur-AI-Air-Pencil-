import cv2


def fingers_up(landmarks):

    if len(landmarks) < 13:
        return False, False

    # Index finger
    index_up = (
        landmarks[8][2] <
        landmarks[6][2]
    )

    # Middle finger
    middle_up = (
        landmarks[12][2] <
        landmarks[10][2]
    )

    return index_up, middle_up


def draw_text(
    frame,
    text,
    position,
    font_size=0.6,
    thickness=2
):

    cv2.putText(
        frame,
        text,
        position,
        cv2.FONT_HERSHEY_SIMPLEX,
        font_size,
        (255, 255, 255),
        thickness,
        cv2.LINE_AA
    )


def draw_header(frame):

    height, width, _ = frame.shape

    cv2.rectangle(
        frame,
        (0, 0),
        (width, 95),
        (25, 25, 25),
        -1
    )

    draw_text(
        frame,
        "AI AIR PENCIL",
        (25, 35),
        1.0,
        2
    )

    draw_text(
        frame,
        "INDEX = DRAW | INDEX + MIDDLE = SELECT",
        (25, 65),
        0.55,
        1
    )

    draw_text(
        frame,
        "C: Clear  S: Save  Q: Quit",
        (25, 88),
        0.45,
        1
    )