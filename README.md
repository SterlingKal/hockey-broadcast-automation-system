# Live Hockey Broadcast Automation System

A real-time broadcast automation system designed to power live hockey streams, integrating custom scorebug graphics, live stat updates, and dynamic goal animations.

This system was built to streamline production during live games by reducing manual work and enabling instant, data-driven graphics updates directly within OBS. It combines Python scripts, Excel automation, and GUI-based controls to create a cohesive workflow for live sports broadcasting.

## Demo

![Demo](assets/demo.gif)

---

## Features

- Real-time Shots on Goal (SOG) tracking from live game data
- Automated Excel-based scorebug integration
- Interactive goal popup system with GUI input and manual trigger controls
- Dynamic player stats + images rendering
- Automatic text file generation for OBS overlays
- Background image switching based on goal scorer

## Technologies Used

- Python
- Excel VBA (scoreboard macros)
- xlwings (Excel automation)
- requests-html (web scraping with JavaScript rendering)
- Tkinter (GUI for live input)
- OBS (Open Broadcaster Software integration)

---

## Project Structure

```bash
Live Hockey Broadcast Automation System/
│
├── requirements.txt
│
├── Excel Scoreboard/
│ ├── GT vs. KSU Scoreboard.xlsm
│ ├── Excel Scoreboard Macros.bas
│ └── update_sog_gamesheet.py
│
├── Goal Popup/
│ ├── Code/
│ │ ├── goal_popup.py
│ │ ├── goal_popup.lua
│ │ └── stats.json
│ │
│ ├── GT Backgrounds/
│ │ └── (player images for goal graphics)
│ │
│ └── Visual Components/
│ ├── goal_line1.txt
│ ├── goal_line2.txt
│ ├── goal_line3.txt
│ ├── goal_line4.txt
│ ├── goal_line5.txt
│ ├── goal_line6.txt
│ └── goal_popup_background.jpg
```

---

## System Overview

### Scorebug + Live Stats Integration

- Scrapes live game data from GameSheet
- Extracts Shots on Goal (SOG)
- Updates Excel scoreboard in real time using xlwings
- Excel feeds into OBS as a live scorebug

### Goal Popup Graphic Automation

- GUI allows quick selection of goal scorer, assists
- Automatically updates player stats, generates formatted text files for OBS, updates player headshot background
- One-button trigger for live broadcast display

## Pipeline

Live Game Data → Python Scraper → Excel Scorebug → OBS
Manual Goal Input → Stats Update → Text Files + Images → OBS Overlay

## Installation

```bash
git clone https://github.com/SterlingKal/hockey-broadcast-automation-system.git
cd hockey-broadcast-automation-system

python3 -m venv venv
source venv/bin/activate

pip3 install -r requirements.txt
```

The requirements.txt includes dependencies for web scraping, Excel automation, and GUI functionality.

## Usage

To run the scoreboard SOG updater, open the Excel file and run:

```bash
cd "Excel Scoreboard"
python3 update_sog_gamesheet.py
```

To run the goal popup system:

```bash
cd "Goal Popup/Code"
python3 goal_popup.py
```

Then select players in GUI, press Enter, and trigger the graphic in OBS. If OBS is not configured, you can still notice the updated image and text in the "Visual Components" folder.

## Notes

- Designed for real-time live broadcast environments
- Combines automated data + manual control for flexibility
- Optimized for low-latency updates during gameplay
- Requires OBS scene setup with text/image sources linked to generated files

## Future Improvements

- Event detection automation (auto goal popup triggering)
- Web-based control panel (e.g. React dashboard)

## Summary

This project demonstrates a full-stack, real-time broadcast automation system that integrates data scraping, GUI interaction, and live graphics rendering to enhance sports production workflows.
