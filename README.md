# 🤖 ROS2 Autonomous Obstacle Avoidance Robot

A modular autonomous robot built using **ROS2 Jazzy** on **Raspberry Pi 3B+**.

---

## 🚀 Features

- Autonomous obstacle avoidance
- ROS2 package-based architecture
- Motor control using L298N
- IR sensor obstacle detection
- One-command robot launch
- Modular and scalable design

---

## 📦 ROS2 Packages

robot_motor
- Controls the motors

sensor_driver
- Reads the IR sensor

obstacle_avoidance
- Makes navigation decisions

robot_bringup
- Launches the entire robot

---

## 🛠 Hardware

- Raspberry Pi 3B+
- L298N Motor Driver
- BO Motors
- IR Obstacle Sensor
- Chassis
- Battery Pack

---

## 📁 Project Structure

```
ros2_robot_ws
│
├── src
│   ├── robot_motor
│   ├── sensor_driver
│   ├── obstacle_avoidance
│   └── robot_bringup
│
├── build
├── install
└── log
```

---

## ▶ Running

```bash
source /opt/ros/jazzy/setup.bash
source install/setup.bash

ros2 launch robot_bringup robot.launch.py
```

---

## 📌 Future Plans

- Keyboard Teleoperation
- Ultrasonic Sensor
- Camera Integration
- YOLO Object Detection
- SLAM Mapping
- Nav2 Navigation

---

Developed by **Samarth Katageri**
