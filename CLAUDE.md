# CLAUDE.md - Repository Guide for AI Assistants

## Project Overview

**The Colorado XC Nexus** is a data-driven web platform dedicated to high school cross country in Colorado. The project provides comprehensive rankings, athlete profiles, race simulation tools, and community content for coaches, athletes, and fans.

### Project Type
- **Primary**: Static web application for Colorado XC Nexus (main project)
- **Secondary**: RD Exam Study App (standalone educational tool)

### Current Status
- Functional single-file prototype with full feature set
- Deployed via GitHub Pages
- Data sourced from web scraping (MileSplit)

---

## Repository Structure

```
colorado-xc-nexus/
├── .github/
│   └── workflows/
│       ├── static.yml       # GitHub Pages deployment workflow
│       └── tstatic.yml      # Duplicate deployment workflow
├── .nojekyll               # Prevents Jekyll processing on GitHub Pages
├── README.md               # User-facing documentation
├── index.html              # Main Colorado XC Nexus application (~28k lines)
├── rd-study-app.html       # Standalone RD Exam study application
└── scraper.py              # Python web scraper for rankings data
```

### Key Files

#### **index.html** (Main Application)
- Single-page application containing the entire Colorado XC Nexus platform
- Includes embedded data, styling, and JavaScript
- Features:
  - Dynamic dashboard homepage
  - State rankings with sortable tables
  - Athlete profile modals with performance charts
  - Interactive race simulator (Monte Carlo)
  - Content sections (Press Box, About, Methodology)
  - Community hub mockup
- **Size**: ~28,000 lines (large file - use offset/limit when reading)
- **Structure**: HTML + inline CSS + inline JavaScript with embedded JSON data

#### **scraper.py** (Data Collection)
- Python web scraper using `requests` and `BeautifulSoup4`
- Scrapes rankings from `co.milesplit.com`
- Configuration:
  - Default limit: 250 athletes per gender
  - Pagination: 50 athletes per page
  - Outputs: `rankings_data.json`
- **Usage**: `python scraper.py`
- **Dependencies**: `requests`, `beautifulsoup4`

#### **rd-study-app.html** (Secondary Application)
- Standalone RD (Registered Dietitian) exam study tool
- Features:
  - Flashcard mode
  - Practice quiz mode
  - Review missed questions
  - Progress tracking with localStorage
  - 40+ study questions across 8 domains
- Self-contained single-file application
- No dependency on main XC Nexus application

---

## Technology Stack

### Colorado XC Nexus (index.html)
- **Structure**: HTML5
- **Styling**:
  - Tailwind CSS (CDN)
  - Custom CSS variables for dark theme
  - Google Fonts (Inter)
- **JavaScript**: Vanilla ES6+
- **Data Visualization**: Chart.js (CDN)
- **Architecture**: Single-page application with view routing
- **Data Storage**: Embedded JSON in script tags

### RD Study App (rd-study-app.html)
- **Structure**: HTML5
- **Styling**: Tailwind CSS (CDN)
- **JavaScript**: Vanilla ES6+
- **Storage**: localStorage for progress tracking
- **Architecture**: Single-page with mode switching

### Data Scraper (scraper.py)
- **Language**: Python 3
- **Libraries**:
  - `requests`: HTTP requests
  - `beautifulsoup4`: HTML parsing
  - `json`: Data serialization

### Deployment
- **Hosting**: GitHub Pages
- **Workflow**: GitHub Actions (automatic on push to main)
- **Build Process**: None (static files served directly)

---

## Development Workflows

### 1. Updating Rankings Data

**Process:**
```bash
# 1. Run the scraper
python scraper.py

# 2. Open the generated rankings_data.json
# 3. Copy the entire JSON content
# 4. Open index.html
# 5. Find the rankingsData constant in the <script> section
# 6. Replace the placeholder with new JSON data
# 7. Test locally by opening index.html in a browser
# 8. Commit and push to deploy
```

**Important Notes:**
- The scraper creates a file named `rankings_data.json` (not tracked in git)
- Data must be manually copied into `index.html`
- No automated data pipeline exists yet

### 2. Modifying the Website

**For Small Changes:**
- Edit `index.html` directly
- Test by opening the file in a modern browser
- Commit and push to deploy

**For Reading index.html:**
```
# File is very large (~28k lines), use offset and limit
# Example: Read lines 1-100
Read(file_path="/home/user/colorado-xc-nexus/index.html", offset=1, limit=100)
```

**For Searching index.html:**
```
# Use Grep for specific content
Grep(pattern="function.*simulate", path="/home/user/colorado-xc-nexus/index.html")
```

### 3. RD Study App Development

- **File**: `rd-study-app.html`
- **Independence**: Completely separate from main XC Nexus app
- **Testing**: Open file directly in browser
- **Data**: Questions embedded in JavaScript array

### 4. Deployment

**Automatic Deployment:**
- Any push to `main` branch triggers GitHub Actions
- Workflow file: `.github/workflows/static.yml`
- Entire repository is deployed to GitHub Pages
- No build step required

**Manual Deployment:**
- Can be triggered via GitHub Actions tab
- Uses `workflow_dispatch` event

---

## Code Architecture

### Colorado XC Nexus (index.html)

#### View System
- Single-page app with view switching
- Views: `home`, `rankings`, `simulator`, `pressbox`, `clubhouse`, `about`
- Navigation controlled by `navigate()` function
- Active view has class `.active`

#### Data Structure
```javascript
const rankingsData = {
    boys: [
        {
            rank: "1",
            name: "Athlete Name",
            grade: "12",
            school: "School Name",
            time: "15:30.00"
        },
        // ... more athletes
    ],
    girls: [ /* same structure */ ]
};
```

#### Key Components
1. **Navigation Bar**: Sticky header with view switching
2. **Dashboard**: Aggregates top athletes and content
3. **Rankings Table**: Sortable, filterable athlete list
4. **Athlete Modal**: Profile popup with Chart.js visualization
5. **Race Simulator**: Monte Carlo simulation engine
6. **Content Sections**: Static content with styling

#### Styling Conventions
- Dark theme with CSS variables in `:root`
- Color scheme:
  - Background: `#111827`
  - Surface: `#1F2937`
  - Primary (accent): `#38BDF8`
  - Text primary: `#F3F4F6`
  - Text secondary: `#9CA3AF`
- Cards use `.card` class with hover effects
- Buttons use `.btn` class with transitions

### RD Study App

#### Study Modes
1. **Flashcards**: Card flip interface with self-assessment
2. **Practice Quiz**: Multiple choice with immediate feedback
3. **Review Mode**: Filter to missed questions only

#### Data Structure
```javascript
const studyQuestions = [
    {
        domain: "nutrition-assessment",
        domainName: "Nutrition Assessment",
        question: "Question text",
        answer: "Detailed answer explanation",
        options: ["Option 1", "Option 2", "Option 3", "Option 4"],
        correctOption: 1 // index of correct option
    },
    // ... more questions
];
```

#### State Management
- Session stats: In-memory object
- Overall stats: localStorage (`rdExamStats`)
- Tracks: total studied, correct, incorrect, missed question indices

---

## Coding Conventions

### HTML
- Semantic HTML5 elements
- Clear ID and class naming
- Inline styles and scripts (single-file architecture)

### CSS
- CSS variables for theming
- Mobile-first responsive design
- Transition effects for interactivity
- Tailwind utility classes supplemented with custom CSS

### JavaScript
- Vanilla JavaScript (no frameworks)
- ES6+ features (arrow functions, const/let, template literals)
- Functions for view management: `navigate()`, `showView()`
- Event listeners attached via `onclick` attributes and `addEventListener`
- No external dependencies besides CDN libraries

### Data Management
- JSON format for athlete data
- Embedded directly in HTML (no external JSON files served)
- Manual data updates required

### Naming Conventions
- Functions: camelCase (`showAthleteProfile`, `runSimulation`)
- Variables: camelCase (`rankingsData`, `currentView`)
- CSS classes: kebab-case (`nav-link`, `hero-gradient`)
- IDs: kebab-case (`home-view`, `rankings-table`)

---

## Working with Large Files

### index.html Strategies

The main file is very large (~28,000 lines). Use these strategies:

**1. Use Read with offset and limit:**
```javascript
// Read first 100 lines
Read(file_path="index.html", offset=1, limit=100)

// Read lines 1000-1100
Read(file_path="index.html", offset=1000, limit=100)
```

**2. Use Grep to find specific sections:**
```javascript
// Find function definitions
Grep(pattern="function.*\\(", path="index.html", output_mode="content", head_limit=20)

// Find specific elements
Grep(pattern="id=\"simulator\"", path="index.html", output_mode="content", -B=5, -A=10)
```

**3. Search for specific features:**
- Scraper integration: Search for `rankingsData`
- Navigation: Search for `navigate(` or `showView(`
- Simulator: Search for `runSimulation` or `monteCarlo`
- Charts: Search for `Chart.js` or `new Chart`
- Modals: Search for `modal-overlay`

**4. When editing:**
- Read the specific section first
- Use Edit with precise old_string/new_string
- Ensure old_string is unique or use context

---

## Important Considerations for AI Assistants

### Data Updates
1. **Never** directly modify the embedded JSON in `index.html` without explicit instruction
2. When updating data, inform the user about the manual scraper workflow
3. The `rankings_data.json` file is generated but not committed to git

### File Size Management
1. Always use offset/limit when reading `index.html`
2. Use Grep for targeted searches
3. Consider using the Task tool for complex analysis of large files

### Testing
1. Changes to HTML files require browser testing
2. No automated test suite exists
3. Manual validation is required for all changes

### Deployment
1. All changes to `main` branch auto-deploy via GitHub Actions
2. No build process means no compilation errors
3. JavaScript errors only appear at runtime in browser

### Two Independent Applications
1. **XC Nexus** (`index.html`): Main project
2. **RD Study App** (`rd-study-app.html`): Separate application
3. These are completely independent - changes to one don't affect the other

### Scraper Considerations
1. Scraper targets `co.milesplit.com` - site structure changes will break it
2. Scraper respects robots.txt via User-Agent header
3. Rate limiting: 50 athletes per page, sequential requests
4. Error handling: Graceful failure with partial data

### Browser Compatibility
1. Requires modern browser (ES6+ support)
2. No IE11 support
3. CDN dependencies require internet connection

---

## Future Development Plans

As documented in README.md, planned enhancements include:

### Backend & Database
- Transition from static JSON to live database (Firebase, Supabase)
- Automated data pipeline
- Real-time updates

### Data Pipeline
- Direct result submission by coaches and timers
- Reduced reliance on scraping
- Structured data collection

### Features
- "Meet Hubs" for major invitationals
- User accounts and authentication
- Full-featured forum with profiles
- Enhanced analytics and visualizations

### Architecture
- Potential migration to framework (React, Vue, Svelte)
- Separation of concerns (move JS/CSS to separate files)
- API layer for data access
- Mobile app development

---

## Common Tasks for AI Assistants

### 1. Adding a New Athlete Manually
Not recommended - use scraper instead. Data is embedded in large JSON structure.

### 2. Modifying Styling
- Locate CSS in `<style>` tags at top of HTML file
- Edit CSS variables in `:root` for theme changes
- Edit class styles for component changes

### 3. Adding New Features
- Add HTML structure in appropriate view section
- Add JavaScript functions in `<script>` section
- Update navigation if adding new view
- Test thoroughly in browser

### 4. Debugging JavaScript
- Look for console.log statements in browser console
- Check for event listeners and onclick handlers
- Verify data structure matches expected format

### 5. Updating RD Study Questions
- Locate `studyQuestions` array in `rd-study-app.html`
- Follow existing question structure
- Ensure `correctOption` index matches options array

### 6. Modifying Scraper
- Edit `scraper.py`
- Adjust `RANKINGS_LIMIT` constant for more/fewer athletes
- Update selectors if MileSplit site structure changes
- Test with `python scraper.py`

---

## Quick Reference

### File Locations
- Main app: `/home/user/colorado-xc-nexus/index.html`
- Study app: `/home/user/colorado-xc-nexus/rd-study-app.html`
- Scraper: `/home/user/colorado-xc-nexus/scraper.py`
- Workflows: `/home/user/colorado-xc-nexus/.github/workflows/`

### External Dependencies (CDN)
- Tailwind CSS: `https://cdn.tailwindcss.com`
- Chart.js: `https://cdn.jsdelivr.net/npm/chart.js`
- Google Fonts: `https://fonts.googleapis.com` (Inter font family)

### Python Dependencies
```bash
pip install requests beautifulsoup4
```

### Git Workflow
```bash
# Make changes to files
git add .
git commit -m "Description of changes"
git push origin main  # Triggers auto-deployment
```

### Testing Locally
- Open HTML files directly in browser (no server needed)
- For scraper: `python scraper.py` (requires dependencies)

---

## Contact & Documentation

- **Repository**: Check README.md for user-facing documentation
- **Issues**: Use GitHub Issues for bug reports and feature requests
- **Changes**: Always reference commit messages in recent commits for context

---

## Version Information

- **Last Updated**: 2025-11-14
- **Primary Branch**: `main`
- **Deployment**: GitHub Pages (auto-deploy on push to main)
- **Current State**: Functional prototype with manual data management

---

## AI Assistant Best Practices

1. **Always read before writing**: Use Read tool before Edit or Write
2. **Handle large files carefully**: Use offset/limit for index.html
3. **Preserve data integrity**: Don't accidentally corrupt embedded JSON
4. **Test changes**: Remind users to test in browser after changes
5. **Respect architecture**: Maintain single-file structure unless refactoring
6. **Document changes**: Provide clear commit messages
7. **Consider both apps**: Remember XC Nexus and RD Study App are separate
8. **Data workflow**: Always mention manual data update process when relevant
9. **Browser requirements**: Consider modern browser feature requirements
10. **Deployment awareness**: Remind users that push to main deploys live

---

*This document is maintained for AI assistants working with this codebase. Keep it updated as the project evolves.*
