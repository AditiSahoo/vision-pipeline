# Modular Vision Pipeline

## Overview
This project implements a modular vision pipeline that processes video input, detects objects, applies business logic, and triggers an API.

## Pipeline Architecture
1. Detection Engine (YOLOv8)
2. Metadata Bridge
3. Business Logic (Speed Detection)
4. API Handler

## Setup Instructions

1. Install dependencies:
pip3 install -r requirements.txt

2. Run the pipeline:
python3 main.py

## Modules

### Detection Engine
- Uses YOLOv8 for object detection
- Detects vehicles (car, bus, truck)

### Metadata Bridge
- Passes detection results between modules

### Business Logic
- Simulates speed detection using random values
- Flags vehicles exceeding threshold (60)

### API Handler
- Sends POST request for each speeding event
- Includes error handling for robustness

## Design Choices
- Modular architecture for scalability
- Used YOLOv8 for efficient detection
- Simulated speed due to lack of tracking
- Added API error handling