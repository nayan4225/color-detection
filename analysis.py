import cv2
import matplotlib.pyplot as plt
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
image = cv2.resize(image, (100, 100))

count = {}
for row in image:
    for b, g, r in row:
        name = get_name(int(r), int(g), int(b))
        count[name] = count.get(name, 0) + 1

names = list(count.keys())
percent = [count[n] / 100 for n in names]
bar_colors = [tuple(v / 255 for v in colors[n]) for n in names]

plt.bar(names, percent, color=bar_colors, edgecolor="black")
plt.title("Colors in the Photo")
plt.ylabel("Percent")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("screenshots/color_chart.png")
plt.show()