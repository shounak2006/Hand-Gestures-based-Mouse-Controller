# Hand-Gestures-based-Mouse-Controller
Gesture-controlled remote interface for Raspberry Pi using Mediapipe and Flask.
This repository contains an implementation of a gesture-driven remote mouse control interface. The system uses the laptop’s webcam to detect hand movements and transmits corresponding mouse-control commands to a Raspberry Pi over HTTP. The Raspberry Pi runs a lightweight command receiver that executes the actions through xdotool inside an X11 session.

The solution enables cursor movement, left/right clicking, and drag operations without physical contact, relying solely on gesture segmentation and event dispatch.

# System Overview

The design follows a distributed architecture:

Laptop (Gesture Processing Layer)

Captures video using the local webcam

Processes hand landmarks with MediaPipe

Interprets gestures (movement, click, drag)

Sends control messages to the Raspberry Pi

# Raspberry Pi (Execution Layer)

Hosts a small Flask endpoint that receives commands

Executes inputs using xdotool

Requires an active X11 desktop session

This separation ensures that gesture processing runs on the laptop while the Pi only handles lightweight execution logic.

# Raspberry Pi Layer — Command Execution

Runs a lightweight Flask server that listens for incoming command

Executes mouse actions using xdotool

Requires an X11 desktop session (Wayland not supported)

Logic stored in:

receiver.py

# Data Flow
Laptop Webcam → Gesture Detection → Action Mapping → HTTP Command → Raspberry Pi → xdotool → Mouse Events


# Features

Index-finger tracking for cursor control

Pinch gesture for left click

Thumb-middle pinch for right click

Long pinch hold for drag operations

Cross-device control through a simple REST API

Modular code separation for clarity and maintenance


# Hand-Gestures-based-Mouse-Controller/
│
├── mouse_gestures.py      # Gesture detection + cursor + click/drag logic
├── pi_sender.py           # Sends commands to Raspberry Pi endpoint
├── receiver.py            # Flask-based command receiver (Pi)
├── launcher.py            # Starts multiple modules
└── README.md              # Documentation


# Gesture Mapping Reference
Gesture	Action
Left hand index movement	Cursor movement
Thumb + index pinch	Left click
Thumb + index hold (1 sec)	Drag
Thumb + middle pinch	Right click
Release of pinch	Mouse-up

# Tracking accuracy depends on:

Lighting conditions

Camera quality

Background contrast

Pi does not respond

Ensure X11 is active (echo $XDG_SESSION_TYPE → must be x11)

Ensure receiver.py is running

Verify laptop and Pi are on the same network

Confirm correct IP in pi_sender.py

Gestures lag or mis-detect

Increase lighting

Keep background uniform

Adjust detection thresholds

# License

This codebase is provided without warranty.
Users may modify or extend it based on their requirements.

