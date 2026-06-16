# Pythonista-Absence-Tracking-Script
An offline, zero-dependency Python script for iOS Pythonista that automates compliance tracking and document compilation. Running 100% locally on a mobile device, it evaluates employee attendance thresholds via O(n) logic and instantly outputs pre-formatted policy text blocks, cutting packet creation time from hours to 30 seconds.

# Supervisor Administrative Assistant: Absence & Compliance Tracker

A lightweight, zero-dependency Python environment designed specifically for iOS (iPad/iPhone) via the Pythonista app. This system acts as a local administrative assistant for supervisors managing large teams, automating the tracking of absence thresholds and dynamically generating HR-compliant documentation for immediate copy-pasting.

## Core Features

*   **100% Offline Execution:** Requires no network connection or external APIs.
*   **Zero Dependencies:** Runs on the Python 3 standard library. No `pip` installations required.
*   **Automated Compliance:** Automatically evaluates rolling 90-day absence windows and triggers Tier 1 (Verbal), Tier 2 (Written), or Tier 3 (Final Action) boilerplate packets.
*   **Persistent Local Storage:** Safely manages up to 60+ employee records using an optimized, flat JSON data ledger.
*   **Foolproof CLI:** Interactive terminal wrapper designed to prevent interpreter crashes from bad inputs.

---

## Prerequisites

*   An iOS device (iPad or iPhone).
*   **[Pythonista 3](http://omz-software.com/pythonista/)** installed via the iOS App Store.

---

## Deployment & Installation

Because the architecture relies on native libraries, deployment is a simple copy-paste operation.

1.  **Create the File:** Open Pythonista, tap the **+** icon, and select **Empty Script**. Name it `admin_assistant.py`.
2.  **Paste the Code:** Copy the full Python script and paste it into your new file.
3.  **Initial Run:** Tap the **Play (▶)** button in the top right corner. The script will execute in the console.
4.  **Initialize the Ledger:** You do not need to manually create a database. Select **Option 1 (Log New Entry)** from the main menu and enter a test record. The script will automatically generate the `employee_absence_ledger.json` file in the same directory.

### Optional: Create a Home Screen Shortcut
To access the assistant like a native iOS app:
1. Open `admin_assistant.py` in Pythonista.
2. Tap the **Wrench (🔧)** icon in the top right.
3. Select **Shortcuts** > **Home Screen**.
4. Customize your icon and tap **Create**.
5. Follow the Safari prompt to **Add to Home Screen**.

---

## Operations Guide

When launched, the CLI will present a main menu with four options:

1.  **Log New Entry:** Captures employee name, shift, date of absence (accepts YYYY-MM-DD or the word "today"), and any relevant supervisor notes.
2.  **Evaluate Employee & Generate Packet:** Prompts for a name, calculates the rolling historical absence window, determines the compliance tier, and prints the exact legal/HR boilerplate required for copy-pasting into official forms.
3.  **Export Data Ledger Summary:** Prints a tabular overview of all employees currently in the system and their active absence counts and tier statuses.
4.  **Exit Application:** Safely terminates the script.

---

## Configuration & Customization

If your HR policies change, you can easily adjust the compliance thresholds. Open `admin_assistant.py` and modify the variables at the top of the file under the `SYSTEM CONFIGURATION` block:

```python
ROLLING_WINDOW_DAYS = 90  # The trailing window to evaluate

# Absence count thresholds
TIER_1_THRESHOLD = 3      # Verbal Warning
TIER_2_THRESHOLD = 5      # Written Warning
TIER_3_THRESHOLD = 7      # Final Administrative Action
