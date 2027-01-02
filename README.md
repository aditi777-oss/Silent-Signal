# Silent Signal

**Team name:** YOUR TEAM NAME

**Access is a journey.** A community-powered campus accessibility map.

## About the app
Silent Signal is a campus accessibility project. It is meant to help people find out what to expect at a place before they travel there. This includes wheelchair users, people with temporary injuries, elderly visitors, parents with strollers and new students.

## The idea behind it
A building can be called accessible and still be hard to reach. A ramp may be blocked, a lift may be out of order, or the only step-free entrance may be hard to find. These problems are often "silent": people face them every day, but the information rarely reaches the next visitor.

Silent Signal turns each person's experience into a signal that others can use. Access is not just one door. It is the whole journey: the path, the entrance, the lift and the signs.

## The problem
- Accessibility information is scattered or missing.
- Conditions change, so old information can mislead.
- There is no simple shared way to report a barrier.

## Our solution
We keep campus places in one list, mark what is still unknown instead of guessing, and let people report barriers they find.

## How it works
1. A user views the campus places and their notes.
2. The user checks the reports for a place.
3. If they find a barrier, a report is sent through the API.
4. Others can read that report while the app is running.

## Main features
- Campus places with location and notes
- Step-free status, shown as "Unknown" until a place is surveyed
- Barrier reports through the API
- A simple webpage linking to the places list

Some map locations are approximate and still need to be verified.

## Technologies used
- Python and Flask
- HTML
- Docker

## Project architecture
```mermaid
flowchart LR
User --> Frontend[Webpage]
Frontend --> Backend[Flask backend]
Backend --> Data[Places and reports]
```
- **Webpage:** what the user opens in the browser.
- **Flask backend:** serves the webpage and the API.
- **Data:** places are stored in `places.py`. Reports are kept in memory and are cleared on restart.

## How to run
```bash
docker compose -f docker/docker-compose.yml up --build
```

## Address
Open http://localhost:8000

## Settings
No settings or API keys are needed.

## API
| Method | Address | Purpose |
|---|---|---|
| GET | `/api/places` | List all places |
| GET | `/api/reports/<place>` | Read reports for a place |
| POST | `/api/reports` | Add a report (`place` and `issue` required) |

## Future scope
- Interactive map with search
- Saving reports in a database
- Comparing routes by reported barriers
- Marking reports as "Still there" or "Fixed"
- Photo reports and moderation

## Team members and work
| Member | Work |
|---|---|
| Aditi Bhagat | Frontend |
| Vani Yadav | Backend (Flask APIs) |
| Ayush Nigam | Database |
| Piyush Hotwani | Map integration |
| Aradhya Gupta | Accessibility, route logic and testing |
