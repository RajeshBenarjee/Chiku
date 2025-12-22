# 🏏 Chiku
### An AI-powered virtual companion for nostalgic hand cricket gameplay
**Project Codename:** *Chiku* — inspired by the nickname of Indian cricketer **Virat Kohli**, symbolizing energy, agility, and passion for the game.


---

## 1. Title

**Hand Cricket Bot** is an AI-based hand gesture recognition system that enables users to play the classic hand cricket game interactively using computer vision and deep learning.

---

## 2. Introduction

Hand Cricket is a nostalgic childhood game cherished by many. However, with changing lifestyles and increasing screen dependency, opportunities for interactive play have reduced.

This project introduces an **AI-powered Hand Cricket Bot** that acts as a virtual bowler, allowing users to play hand cricket in a fun, engaging, and interactive manner using a camera.

Currently developed as **Phase I**, the focus is on building a **reliable real-time hand gesture recognition system** using **YOLOv8**, computer vision, and deep learning techniques.

**Keywords:** Hand Gesture Recognition, Computer Vision, Deep Learning, YOLOv8, Human–AI Interaction, Game AI

---

## 3. System Flow Diagram (Visual)
![Hand Cricket System Flow](hand_cricket_flowchart.png)

---

## 4. User Instructions

1. Launch the application and allow camera access.
2. Position your hand clearly in front of the camera.
3. Display a valid hand gesture representing a number.
4. The AI acts as the bowler and generates its gesture internally.
5. Game Rules:
   - **Same gesture (AI = User) → OUT**
   - **Different gesture → Score added**
   - **Invalid gesture → Ignored**
6. Continue playing until the batsman is out.

---

## 5. Known Issues / Future Plans

### Known Issues
- Gesture accuracy may drop under poor lighting.
- Limited to hand cricket gestures only.
- Minor latency on low-end systems.

### Future Plans
- Add support for multiple gesture-based games.
- Improve robustness across lighting and backgrounds.
- Add visual celebrations (century, duck).
- Build a **robotics-based prototype**, combining **AI, computer vision, and physical interaction**.

---

✅ **Current Status:** Phase I completed  
🚀 **Next Phase:** Multi-game expansion and robotics integration
