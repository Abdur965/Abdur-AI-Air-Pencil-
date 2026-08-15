import cv2
import mediapipe as mp


class HandDetector:

    def __init__(
        self,
        max_num_hands=1,
        detection_confidence=0.7,
        tracking_confidence=0.7
    ):

        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_num_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence
        )

        self.results = None

    def find_hands(self, frame, draw=True):

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        self.results = self.hands.process(rgb)

        if self.results.multi_hand_landmarks:

            for hand_landmarks in self.results.multi_hand_landmarks:

                if draw:

                    self.mp_draw.draw_landmarks(
                        frame,
                        hand_landmarks,
                        self.mp_hands.HAND_CONNECTIONS
                    )

        return frame

    def get_landmarks(self, frame, hand_index=0):

        landmark_list = []

        if self.results is None:
            return landmark_list

        if self.results.multi_hand_landmarks:

            if hand_index < len(
                self.results.multi_hand_landmarks
            ):

                hand = self.results.multi_hand_landmarks[
                    hand_index
                ]

                height, width, _ = frame.shape

                for index, landmark in enumerate(
                    hand.landmark
                ):

                    x = int(landmark.x * width)
                    y = int(landmark.y * height)

                    landmark_list.append(
                        (index, x, y)
                    )

        return landmark_list

    def close(self):

        self.hands.close()