# College Inquiry Chatbot on Google Cloud Platform (GCP)

A cloud-native, responsive virtual assistant deployed on GCP to handle 15+ categories of college-related queries (such as tuition, courses, housing, admissions, and library services). 

This project demonstrates a production-ready cloud architecture: hosting a frontend web client with auto-scaling, proxying requests to an orchestrator backend, and communicating with natural language processing APIs.

---

## Architecture Overview

```mermaid
graph TD
    A[Student / Web Browser] -->|HTTPS Chat Interface| B[Google App Engine: Frontend]
    B -->|Fetch Web Page & Auto-scale| A
    B -->|API Request: Send User Message| C[Google Compute Engine VM: Backend]
    C -->|Detect Intent Request| D[Google Dialogflow ES Agent]
    D -->|Match Intent & Extract Entities| D
    D -->|Detect Intent Response| C
    C -->|Dynamic Query / API Hook| E[(Mock College Database / JSON)]
    C -->|Process & Return Answer| B
```

* **Frontend (Google App Engine)**: A sleek glassmorphic chatbot UI built with HTML, CSS, and JS, wrapped in a Flask server. Deployed with **auto-scaling** enabled (min 1, max 10 instances) to handle variable user traffic loads.
* **Backend Orchestrator (Google Compute Engine)**: A Python Flask API running as a background `systemd` daemon service on an `e2-micro` VM. It receives user inputs, communicates with Dialogflow, and runs server-side logic.
* **Natural Language Processing (Google Dialogflow ES)**: Handles 15+ intent categories, parsing user input into matching intents and structured entities.

---

## Screen Captures

### 1. App Engine Successful Deployment
Below is the successful deployment process and traffic split configuration using the Google Cloud CLI (`gcloud app deploy`):

<img width="1896" height="797" alt="Screenshot 2026-06-25 185811" src="https://github.com/user-attachments/assets/e8738022-3546-451f-8bec-3add1e3fe465" />

### 2. Conversational Chatbot UI
Here is the live glassmorphic chatbot interface handling student housing and tuition inquiries:

<img width="1917" height="868" alt="Screenshot 2026-06-25 184535" src="https://github.com/user-attachments/assets/cb61c57b-6272-4952-8dbb-19ad38153720" />

---

## 15+ Chatbot Intent Categories
The Dialogflow agent is configured to resolve query structures across these categories:
1. **Admissions** (Requirements, applications, deadlines)
2. **Tuition & Fees** (Cost per credit, in-state vs. out-of-state)
3. **Financial Aid** (FAFSA, scholarships)
4. **Housing & Dorms** (Room options, roommate matching)
5. **Courses & Majors** (Available degrees, registration)
6. **Academic Calendar** (Semester dates, holidays)
7. **Campus Life** (Clubs, societies)
8. **Athletics** (Gym hours, sports teams)
9. **Library Services** (Library hours, study rooms)
10. **Career Services** (Internships, job fairs)
11. **Student Health** (Clinic location, clinic hours)
12. **International Students** (Visa and I-20 details)
13. **IT Support** (Wi-Fi access, portal credentials)
14. **Parking & Transit** (Parking permits, shuttle routes)
15. **Meal Plans** (Dining plans, dining hours)

---

## Technologies Used
* **Cloud Platform**: Google Cloud Platform (GCP)
* **NLP / AI**: Google Dialogflow (ES)
* **Compute Services**: Google Compute Engine (GCE), Google App Engine (GAE)
* **Backend Framework**: Python, Flask, Gunicorn / Waitress
* **Frontend Design**: HTML5, CSS3 (Vanilla Glassmorphism), Javascript (Fetch API)
* **Version Control**: Git, GitHub
