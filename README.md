
# BoilerClubs

## Problem Statement

Finding clubs at Purdue can be overwhelming, especially for new
students who are unfamiliar with campus organizations. Students
may have to visit multiple websites to find clubs that match
their interests.

BoilerClubs is a web application that simplifies club discovery
by allowing students to search, filter, and save campus
organizations in one place.

## Features

- Browse a directory of 10 Purdue clubs.
- Search for clubs by name.
- Filter clubs by category.
- Combine search and category filters.
- View club descriptions, meeting information, and events.
- Access club websites directly.
- Save and remove favorite clubs.
- Retain favorites after refreshing the browser.
- Use a responsive interface with Purdue-inspired colors.

## How It Works

The Flask backend loads club information from a JSON file.
When a user searches for a club or selects a category, Flask
processes the request and filters the dataset.

Jinja templates generate the HTML page using the filtered
results. Bootstrap and custom CSS provide the layout and styling.

JavaScript handles the favorites feature using localStorage,
allowing users to save clubs without creating an account.

## System Architecture

![BoilerClubs System Architecture](docs/architecture.svg)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend logic |
| Flask | Web application framework |
| JSON | Club data storage |
| HTML | Website structure |
| CSS | Custom styling |
| Bootstrap | Responsive interface |
| Jinja | Dynamic HTML templates |
| JavaScript | Interactive favorites feature |
| localStorage | Persistent browser storage |
| unittest | Automated testing |
| Git and GitHub | Version control |
| VS Code | Development environment |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Monish-Mamilla/boilerclubs.git
cd boilerclubs
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

macOS or Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

Open the following address in a web browser:

```text
http://127.0.0.1:5000
```

An internet connection is required to load Bootstrap from its CDN.

## Example Input and Output

### Example 1: Search by name

Input: Hackers

Output: Purdue Hackers

### Example 2: Filter by category

Input: Engineering

Output:

- Purdue Space Program
- Autonomous Robotics Club
- Purdue Solar Racing

### Example 3: Combined search and filtering

Search: Purdue

Category: Engineering

Output:

- Purdue Space Program
- Purdue Solar Racing

### Example 4: Save a favorite

Click Save Club on Purdue Hackers.

The button changes to Saved, and the club remains saved
after refreshing the page.

## Testing

Run the automated tests using:

```bash
python -m unittest test_app -v
```

The test suite covers:

- JSON data loading
- Homepage availability
- Club name searching
- Case-insensitive searching
- Empty search inputs
- Searches with no matching results
- Category filtering
- Combined search and filtering
- Flask route responses

The favorites feature can be tested manually by saving a club,
refreshing the page, and verifying that the club remains saved.

## Project Structure

```text
boilerclubs/
├── data/
│   └── clubs.json
├── docs/
│   └── architecture.svg
├── static/
│   ├── style.css
│   └── script.js
├── templates/
│   └── index.html
├── .gitignore
├── app.py
├── requirements.txt
├── test_app.py
└── README.md
```

## Development Roadmap

### Core Features

- [x] Initialize repository and development environment
- [x] Create Flask application
- [x] Build JSON club dataset
- [x] Implement data loading
- [x] Display club information
- [x] Implement club name search
- [x] Add category filtering
- [x] Style the interface with Bootstrap
- [x] Create automated tests

### Additional Features

- [x] Save favorite clubs
- [x] Persist favorites using localStorage
- [x] Develop favorites on a separate Git branch
- [x] Merge favorites feature into main

### Future Improvements

- [ ] Expand the club dataset
- [ ] Add live event and meeting updates
- [ ] Search club descriptions and interests
- [ ] Add user accounts
- [ ] Synchronize favorites across devices
- [ ] Deploy the application online

## Limitations

The application currently uses a small, static JSON dataset.
Meeting times and events are not automatically updated.
Students should confirm current information on club websites.

Favorites are stored in the user's browser and are not
synchronized across devices.

## Video Demonstration

Video link will be added after recording the project demonstration.

## Disclaimer

BoilerClubs is an independent student project and is not an
official Purdue University application.
