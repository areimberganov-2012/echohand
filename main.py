import cv2

LANGUAGES = {
    "uz": {"title": "EchoHand", "status": "Kamera faol — qolni korsating"},
    "en": {"title": "EchoHand", "status": "Camera active — show your hand"},
    "ru": {"title": "EchoHand", "status": "Камера активна — покажите руку"},
}


def main(lang: str = "uz") -> None:
    texts = LANGUAGES.get(lang, LANGUAGES["uz"])
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Kamera ochilmadi.")
        return

    print(f"{texts['title']} | {texts['status']} (chiqish: 'q')")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.putText(
            frame,
            texts["status"],
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2,
        )
        cv2.imshow(texts["title"], frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main("uz")