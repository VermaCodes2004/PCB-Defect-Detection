from ultralytics import YOLO
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
#  Class names
CLASS_NAMES = [
    'open_circuit',
    'short',
    'mouse_bite',
    'spur',
    'spurious_copper',
    'missing_hole'
]

#  Load model
model = YOLO("best.pt")


#  Detection
def detect_defects(img_path):
    return model(img_path)


# Crop regions
def crop_regions(results, test_img, template_img):
    crops = []

    for box in results[0].boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])

        test_crop = test_img[y1:y2, x1:x2]
        template_crop = template_img[y1:y2, x1:x2]

        crops.append((test_crop, template_crop, box))

    return crops


#  Severity calculation
def calculate_severity(test_crop, template_crop):
    diff = cv2.absdiff(test_crop, template_crop)

    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 30, 255, cv2.THRESH_BINARY)

    kernel = np.ones((3, 3), np.uint8)
    clean = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)
    clean = cv2.morphologyEx(clean, cv2.MORPH_CLOSE, kernel)

    defect_pixels = cv2.countNonZero(clean)
    total_pixels = clean.shape[0] * clean.shape[1]

    if total_pixels == 0:
        return "Low", 1, 0

    area_percent = (defect_pixels / total_pixels) * 100

    if area_percent < 5:
        return "Low", 1, area_percent
    elif area_percent < 15:
        return "Medium", 2, area_percent
    else:
        return "High", 3, area_percent


# Final decision
def get_final_decision(scores):
    if not scores:
        return "No Defect Detected!"

    max_score = max(scores)

    if max_score == 3:
        return "Reject", "High"
    elif max_score == 2:
        return "Inspect", "Medium"
    else:
        return "Rework", "Low"


def get_template_path(test_path):
    filename = os.path.basename(test_path)

    # remove duplicates like (1), (2)
    filename = filename.split(" (")[0]

    template_path = os.path.join("pcb_templates", "test", filename)

    return template_path

# save yolo annotated image
def save_detection_image(results, save_path):
    annotated_img = results[0].plot()
    cv2.imwrite(save_path, annotated_img)


# MAIN FUNCTION
def run_pipeline(test_path):

    template_path = get_template_path(test_path)

    if not os.path.exists(template_path):
        print(" Template not found:", template_path)
        return None

    test_img = cv2.imread(test_path)
    template_img = cv2.imread(template_path)

    results = detect_defects(test_path)

    output_img_path = os.path.join("static", "output.jpg")
    save_detection_image(results, output_img_path)

    crops = crop_regions(results, test_img, template_img)

    scores = []
    output = []

    for i, (test_crop, template_crop, box) in enumerate(crops):

        severity, score, area = calculate_severity(test_crop, template_crop)
        scores.append(score)

        cls = int(box.cls[0])
        conf = float(box.conf[0])

        output.append({
            f"type": CLASS_NAMES[cls],
            "confidence": round(conf, 2),
            "area_percent": round(area, 2),
            "severity": severity
        })

    final_decision, overall_severity = get_final_decision(scores)

    return {
        "defects": output,
        "final_decision": final_decision,
        "overall_severity": overall_severity,
        "image_path": "output.jpg"
    }



