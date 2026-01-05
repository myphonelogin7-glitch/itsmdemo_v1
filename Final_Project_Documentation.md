# AI Agent Tina - Incident Management System
## Comprehensive Project Documentation
**Date:** January 05, 2026
**Prepared For:** Project Stakeholders
**Version:** 1.0

---

## Cover Letter

**Subject:** Submission of Final Project Documentation

Dear User,

I am pleased to submit the comprehensive documentation package for the **AI Agent Tina - Incident Management System**.

This document serves as the "source of truth" for the entire project, consolidating technical specifications, architectural blueprints, AI logic implementation, and future integration roadmaps into a single, structured resource.

**About This Document:**
*   **Purpose**: To provide a holistic view of the system, ranging from high-level architectural logic to granular troubleshooting steps.
*   **Target Audience**:
    *   **Stakeholders**: For understanding the "Why" and "What" (See *Executive Summary* and *Roadmap*).
    *   **Architects**: For system design verification (See *System Architecture*).
    *   **Developers**: For setup and code logic (See *Technical Specifications* and *AI Concepts*).
    *   **Operators**: For usage instructions (See *User Guide*).

We have structured this document to flow logically from concept to code, ensuring easy navigation.

Sincerely,

**Prem Kumar. A**
*AI Agent & Developer*

---

<div style="page-break-after: always;"></div>

## 1. Executive Summary

**AI Agent Tina** is a next-generation automated incident management dashboard designed to streamline IT Operations. It leverages generative AI, voice synthesis, and intelligent automation to analyze, assign, and resolve incidents with minimal human intervention.

### Key Features
*   **Intelligent Analysis**: Uses **Google Gemini 1.5 Flash** to automatically triage incidents and perform Root Cause Analysis.
*   **Interactive Voice Assistant**: "Tina" verbally announces assignments and status updates in a professional tone, creating an immersive "Command Center" experience.
*   **Automated Assignment**: Smart routing logic based on a Shift Roster ensures tickets are assigned to the right person at the right time.
*   **Omni-Channel Simulation**: Simulates notifications via Email and MS Teams to demonstrate enterprise connectivity.
*   **Real-Time Dashboard**: Live counters, countdown timers, and dynamic status updates.

---

## 2. System Architecture

The application is built on a **Streamlit** (Python) user interface, backed by intelligent Python services for logic and Google Gemini for AI reasoning.

![System Architecture Diagram](system_architecture_diagram_1767584315888.png)

### Core Components
*   **Streamlit App (app.py)**: The main entry point handling the frontend UI and global styling.
*   **Dashboard Controller (dashboard.py)**: Manages the real-time UI, auto-assignment timer, and JavaScript injections for voice/toasts.
*   **Incident Engine (incidents.py)**: Handles mock ticket generation, state management, and processing loops.
*   **Shift Roster (roster.py)**: A logic module that validates personnel availability against "Week Off" or "Leave" statuses.

---

<div style="page-break-after: always;"></div>

## 3. Data Flow and Logic

The lifecycle of an incident in "Agent Tina" follows a strict, deterministic flow enhanced by AI.

![Data Flow Diagram](data_flow_diagram_1767584338516.png)

### Step-by-Step Flow
1.  **Incident Generation**: User triggers the creation of mock data (e.g., "Replica Lag on DB Server").
2.  **Auto-Assignment Trigger**: A countdown timer reaches zero, initiating the processing batch.
3.  **AI Analysis**: The system sends the ticket description to the **Google Gemini API**, which returns a JSON object containing the Incident Classification and Resolution Steps.
4.  **Roster Lookup**: The system queries `roster.py` to find an "Active" engineer for the identified Assignment Group.
5.  **Decision and Assignment**: The ticket is updated with an Assignee and moved to "In Progress".
6.  **Notification**: The Dashboard triggers a Voice Announcement and visual Toasts (Team/Email).

---

## 4. Technical Specifications

### System Requirements
*   **OS**: Windows / Linux / MacOS
*   **Python Version**: 3.9+
*   **Hardware**: Minimum 4GB RAM (for local operation), Internet Connection (for API access).

### Technology Stack
*   **Frontend**: Streamlit
*   **Language**: Python
*   **AI Model**: Google Gemini 1.5 Flash (via `langchain-google-genai`)
*   **PDF Generation**: `fpdf`
*   **State Management**: `st.session_state` (In-Memory)

### Directory Structure
```text
/
├── app.py                 # Main Application Entry
├── dashboard.py           # Dashboard UI Logic
├── incidents.py           # Backend Processing
├── roster.py              # Personnel Management
├── llm_utils.py           # AI/LLM Integration
├── assets/                # Images & Resources
└── requirements.txt       # Dependencies
```

---

<div style="page-break-after: always;"></div>

## 5. AI Concepts and Implementation

The "Intelligence" of Agent Tina relies on the **Persona-Based Interaction** model.

### AI Strategies
1.  **Role Prompting**: The LLM is instructed: *"You are Agent Tina, an expert Intelligent Operations Commander."* This ensures responses are crisp, professional, and authoritative.
2.  **RAG-Lite (Context Injection)**: Instead of a heavy vector database, we inject the *current session's incident table* directly into the chat prompt. This allows the user to ask "How many P1 tickets do we have?" and get an accurate answer in real-time.
3.  **Deterministic Fallback**: If the Internet cuts out or the API Key fails, the system seamlessly switches to "Offline Mode," utilizing hardcoded templates for resolutions so the simulation never breaks.

---

## 6. ITSM Integration and Roadmap

This section outlines how to move from "Simulation" to "Production".

### Integration Requirements
To connect "Agent Tina" to tools like **ServiceNow**, **BMC Helix**, or **Remedy**:
*   **Middleware**: A hosting server (AWS EC2 / Azure VM) running the Python backend.
*   **Auth**: A dedicated Service Account in the ITSM tool with `REST_API` roles.
*   **Webhooks**: Configure the ITSM tool to send a Webhook to Tina on `Ticket_Create` events.

### Future Enhancements (Roadmap)
*   **Phase 1: Real-Time Voice**: Two-way conversation using WebSockets (speak to assign tickets).
*   **Phase 2: Self-Healing**: Integration with Ansible to actually *execute* the fix (e.g., "Restart Server") when approved.
*   **Phase 3: Predictive Analytics**: Using historical data to forecast incident spikes.

---

<div style="page-break-after: always;"></div>

## 7. User Guide and Demo

### Getting Started
1.  **Login**: Use `admin`/`admin`.
2.  **Navigate**: Use the Sidebar to switch between "Dashboard" and "Shift Roster".

### Standard Demo Flow
1.  **Generate**: Click "Generate Incidents" in the sidebar.
2.  **Wait**: Watch the countdown timer (Red, 20px font).
3.  **Observe**: Listen for the beep and voice announcement.
4.  **Download**: Click a resolved ticket to download the **AI-Generated Resolution PDF**.
5.  **Chat**: Ask the Copilot, *"What is the status of the Database ticket?"*

---

## 8. Troubleshooting

| Issue | Cause | Solution |
| :--- | :--- | :--- |
| **No Voice Audio** | Browser Autoplay Policy | Click anywhere on the dashboard to interact with the DOM, then wait for the next cycle. |
| **"API Key Missing"** | Environment Variable | Ensure `GOOGLE_API_KEY` is set in your system environment. |
| **Timer Frozen** | Session State Stall | Refresh the page (`F5`). |

---

*End of Document*
