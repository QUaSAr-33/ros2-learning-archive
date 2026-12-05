# 🔥 ROS2 Fire Detection System (Webcam → Arduino)

A modular ROS2 vision project that detects fire using a webcam and triggers an LED via Arduino Uno.

---

## 🧭 System Architecture

Webcam → Fire Detection → Decision Filter → Arduino → LED

Nodes:

* `webcam_node` — Publishes camera frames
* `fire_detection_node` — Detects fire using HSV segmentation
* `decision_node` — Filters false positives
* `arduino_serial_node` — Sends serial commands
* `visualization_node` — OpenCV monitoring overlay

---

## 🚀 Features

* Real-time fire detection
* Modular ROS2 node design
* OpenCV visualization
* Serial hardware actuation
* Launch file orchestration
* Multi-terminal debugging support

---

## 🛠️ Hardware Used

* Arduino Uno
* LED (Pin 13)
* USB Serial Communication
* Webcam

---

## ▶️ Run

```bash
colcon build
source install/setup.bash
ros2 launch fire_detection_system fire_system_separate.launch.py
```

---

## 🧪 Detection Method

HSV color segmentation:

Fire range:

* Hue: 0–35
* Saturation: 150–255
* Value: 150–255

---

## 📌 Future Improvements

* YOLOv8 fire detection
* Thermal camera integration
* SMS / IoT alerts
* Relay water pump control
* micro-ROS Arduino node
