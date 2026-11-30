
# BoilerClubs

## Problem Statement

Finding clubs at Purdue can be overwhelming, especially for new
students who are unfamiliar with campus organizations. Students
may have to visit multiple websites to find clubs that match
their interests.

BoilerClubs simplifies this process by allowing students to
search, filter, and save campus organizations in one place.

## Features

- Browse 10 Purdue clubs.
- Search for clubs by name.
- Filter clubs by category.
- View club descriptions, meeting information, and events.
- Access club websites directly.
- Save and remove favorite clubs.
- Retain favorites after refreshing the browser.
- Responsive interface with Purdue-inspired colors.

## How It Works

The Flask backend loads club information from a JSON file.
When a student searches for a club or selects a category,
Flask filters the dataset and passes the results to a Jinja
template.

Bootstrap and custom CSS provide the website layout and styling.
JavaScript uses localStorage to save favorite clubs without
requiring users to create an account.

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
| JavaScript | Favorites functionality |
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

Open the following address in your browser:

http://127.0.0.1:5000

An internet connection is required to load Bootstrap.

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
after refreshing the browser.

## Testing

Run the automated tests using:

```bash
python -m unittest test_app -v
```

The automated tests cover data loading, homepage availability,
search functionality, category filtering, combined filtering,
and searches with no matching results.

The favorites feature can be tested manually by saving a club,
refreshing the page, and checking whether it remains saved.

## Development Roadmap

### Core Features

- [x] Initialize repository and development environment
- [x] Create Flask application
- [x] Build JSON club dataset
- [x] Implement data loading
- [x] Display club information
- [x] Implement club name search
- [x] Add category filtering
- [x] Style website with Bootstrap
- [x] Create automated tests

### Additional Features

- [x] Save and remove favorite clubs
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

The application uses a small, static JSON dataset.
Meeting times and events are not automatically updated.
Students should confirm current information on club websites.

Favorites are stored locally in the browser and are not
synchronized across devices. The favorites view operates
within the current search and category results.

## Video Demonstration

[BoilerClubs Project Demonstration](https://drive.google.com/file/d/18JuP3nBI7w10F8YpEHKNDA8soocPEAe2/view?usp=sharing)


