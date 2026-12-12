# Color Detection Project

An interactive Python app that shows the name of a color when you click on an image, and filters colors using HSV sliders.

## Tools
Python, OpenCV, Matplotlib

## How to Run
    pip install opencv-python matplotlib
    python main.py
    python analysis.py

## Data
- Color list: 13 colors with their RGB values, defined in the code
- Photo source: (Downloaded from the internet)

## Method
1. Resized the photo
2. Read the RGB values of the clicked pixel
3. Found the closest color in the list and displayed its name
4. Filtered colors using an HSV hue range
5. Calculated the percentage of each color and plotted a bar chart

## Screenshots
![Click result](screenshots/click_result.png)
![Sea filter](screenshots/sea_filter.png)
![Sky filter](screenshots/sky_filter.png)
![Color chart](screenshots/color_chart.png)

## Insights
- Blue is the most common color in the photo (mainly the sky)
- Turquoise is the second most common color (mainly the sea)
- Some white clouds turned black in the HSV filter because their saturation is low

## Limitations
- The color list is small, so similar shades can get the same name
- Lighting and shadows can change the detected color