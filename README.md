The Colorado XC Nexus
The Colorado XC Nexus is a modern, data-driven web platform dedicated to providing in-depth analysis, comprehensive rankings, and a vibrant community hub for high school cross country in Colorado. This project was born out of a desire to create a resource that goes beyond simple results, offering the kind of expert insight and powerful tools that coaches, athletes, and fans deserve.
✨ Core Features
This repository contains a fully-functional, single-file prototype of the website with the following features implemented:
	•	Dynamic Dashboard Homepage: A landing page that immediately surfaces the most relevant information: top-ranked athletes, a featured article, and the latest community discussions.
	•	Comprehensive State Rankings: A full-featured rankings page with sortable data for the top 25+ boys and girls in the state.
	•	Clickable Athlete Profiles: Every athlete in the rankings has an auto-generated profile page, complete with their season-best time, rank, and a chart for visualizing performance progression.
	•	Interactive Race Simulator: A powerful tool that allows users to select multiple teams and run a Monte-Carlo simulation to predict meet outcomes based on current data.
	•	In-depth Content Sections:
	◦	The Press Box: A clean, modern layout for hosting feature articles and deep-dive analysis.
	◦	About & Methodology: A transparent and detailed explanation of the site's purpose and the "Reference Runner" methodology used for its speed ratings.
	•	Community Hub: A mock-up of "The Clubhouse" community forum.
💻 Technology Stack
This project is built with a lightweight and modern front-end stack, designed for speed and accessibility.
	•	Structure: HTML5
	•	Styling: Tailwind CSS
	•	Interactivity: Vanilla JavaScript (ES6)
	•	Data Visualization: Chart.js
	•	Data Sourcing: Python (requests, BeautifulSoup)
📊 Data Sourcing & Setup
The athlete and performance data is the backbone of this platform. The current data was sourced via a Python script (scraper.py) that scrapes public rankings from co.milesplit.com.
To run this project locally and populate it with the latest data:
	1	Run the Scraper: Make sure you have Python installed with the requests and beautifulsoup4 libraries. Run the scraper from your terminal: python scraper.py
	2	
	3	 This will generate a file named rankings_data.json in the same directory.
	4	Update the Data: Open the newly created rankings_data.json and copy its entire content.
	5	Paste into the Website: Open index.html and find the <script> tag at the bottom. Inside, locate the rankingsData constant and replace its placeholder content with the data you just copied. // Inside index.html
	6	const rankingsData = {
	7	    // PASTE YOUR FULL JSON CONTENT HERE
	8	};
	9	
	10	
	11	View the Site: Open the index.html file in any modern web browser. The site is now fully functional with the complete dataset.
🚀 Future Development
This repository serves as the foundation for the project. Key areas for future development include:
	•	Backend & Database: Transitioning the static JSON data to a live database (e.g., Firebase, Supabase) that can be updated automatically.
	•	Primary Data Pipeline: Building out functionality for coaches to submit rosters and for timers to submit official results, reducing reliance on scraping.
	•	"Meet Hubs": Creating dedicated pages for major invitationals that aggregate all related content (previews, photos, results, analysis).
	•	User Accounts & Community: Developing a full-featured forum with user profiles and notifications.

 
