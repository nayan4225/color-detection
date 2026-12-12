import cv2
colors = {
    "Red": (255, 0, 0),
    "Green": (0, 255, 0),
    "Dark Green": (0, 100, 0),
    "Blue": (0, 0, 255),
    "Sky Blue": (80, 170, 240),
    "Turquoise": (0, 220, 220),
    "Navy": (0, 0, 128),
    "Yellow": (255, 255, 0),
    "Orange": (255, 165, 0),
    "Brown": (140, 80, 30),
    "Gray": (128, 128, 128),
    "Black": (0, 0, 0),
    "White": (255, 255, 255),
}

def get_name(r, g, b):
    best_name = ""
    best_diff = 1000
    for name, (R, G, B) in colors.items():
        diff = abs(r - R) + abs(g - G) + abs(b - B)
        if diff < best_diff:
            best_diff = diff
            best_name = name
    return best_name

image = cv2.imread("photo.jpg")
height, width = image.shape[:2]
scale = min(900 / width, 600 / height, 1)
image = cv2.resize(image, None, fx=scale, fy=scale)

def on_click(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        b, g, r = image[y, x]
        r, g, b = int(r), int(g), int(b)
        print(get_name(r, g, b), r, g, b)
        name = get_name(r, g, b)
        shown = image.copy()
        cv2.rectangle(shown, (10, 10), (250, 60), (255, 255, 255), -1)
        cv2.putText(shown, name, (20, 47), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
        cv2.imshow("my photo", shown)

cv2.namedWindow("My Photo")
cv2.setMouseCallback("My Photo", on_click)

cv2.imshow("My Photo", image)
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

def nothing(x):
    pass

cv2.namedWindow("filter")
cv2.createTrackbar("H min", "filter", 0, 179, nothing)
cv2.createTrackbar("H max", "filter", 179, 179, nothing)

while True:
    if cv2.getWindowProperty("filter", cv2.WND_PROP_VISIBLE) < 1:    # nayi line
        break        
    low = cv2.getTrackbarPos("H min", "filter")
    high = cv2.getTrackbarPos("H max", "filter")
    mask = cv2.inRange(hsv, (low, 50, 50), (high, 255, 255))
    result = cv2.bitwise_and(image, image, mask=mask)
    cv2.imshow("filter", result)
    if cv2.waitKey(20) & 0xFF == ord("q"):
        break

cv2.destroyAllWindows()