<div align="center">
 
# ♿🚕 Silent Signal
 
### Find an accessible way. Share the ride. Travel safer.
 
**Team:** TEAM_NAME • **Campus:** VIT Bhopal
 
</div>
 
---
 
## 🚧 The problem
- A "shortest route" with stairs is useless to a wheelchair user.
- Broken lifts and blocked paths are often discovered too late.
- Students travelling alone pay the whole cab fare.
 
## 💡 Our solution
One app that shows what is waiting on the way and helps students share a cab to get there.
 
## ✅ Status
 
| Feature | Status |
|---|---|
| Match riders (same destination, within 30 min) | Working, sample data |
| Split the fare | Working, sample data |
| Accessibility map and route scoring | Planned |
| Cab booking to Bhopal and Indore stops | Planned |
| ₹50 reward per new verified barrier report | Planned |
| Driver checks, ratings, SOS | Planned |
 
## ⚙️ How ride matching works
```mermaid
flowchart LR
  A[Enter destination, time, fare] --> B[Find rides within 30 minutes]
  B --> C[Check free seats]
  C --> D[Show your share]
```
 
## 💰 Business model (planned)
- Commission on each cab booking
- Free users see a 30-second ad at start
- ₹50 a month removes ads
- SOS is never delayed by an ad
 
## 🛠️ Tech stack
Python • Flask • HTML • CSS • JavaScript • Docker
 
## 🚀 Run
    docker compose -f docker/docker-compose.yml up --build
 
Open http://localhost:3000. Try **Railway station**, **18:00**, fare **600**: your share is ₹300.
 
## 📁 Structure
```
src/      backend and frontend code
test/     tests for both
docker/   Dockerfiles and compose file
ppt/      link to slides
demo/     link to demo video
```
 
## 👥 Team
Aditi Bhagat • Vani Yadav • Ayush Nigam • Piyush Hotwani • Aradhya Gupta
 
