# Silent Signal

**Access is a journey.** A community-powered campus accessibility map, built for a hackathon.

## The problem
A place can be accessible on paper but not in practice. Confusing entrances, blocked paths and missing information are hard to spot before you leave.

## Features
- **Map:** campus places, with pins showing whether the entrance is step-free
- **Place details:** step-free entrance, lift, signage and last-checked date
- **Reports:** users can report a barrier; new reports are marked "Unverified"
- **Route comparison:** two preset routes, with their distance and reported barriers

## Built with
Python, Streamlit, Folium (Leaflet and OpenStreetMap) and SQLite

## Project files
| File | Purpose |
|---|---|
| `app.py` | Main app |
| `database.py` | Stores places and reports |
| `map_view.py` | Draws the map |
| `routes.py` | Compares routes |
| `requirements.txt` | Libraries to install |

## How to run
1. Install Python.
2. Download this repository and open the folder in a terminal.
3. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
4. Start the app:
   ```
   streamlit run app.py
   ```

## Limitations
- This is a prototype with a small set of places, some of which may be sample data.
- Reports are not yet moderated, so check conditions on site.
- Routes are entered by hand, not calculated automatically.
- On a free online host, saved reports may be lost when the app restarts.

## Future plans
Photo reports, moderation, more places and automatic route ranking.

## Team
- Aditi Bhagat
- Vani Yadav
- Ayush Nigam
- Piyush Hotwani
- Aradhya Gupta 
  
