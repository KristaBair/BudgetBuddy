# Overview

Budget Buddy is a personal finance web application that helps users create and manage budgets using the 50/30/20 rule (50% needs, 30% wants, 20% savings). The application provides AI-powered suggestions to optimize spending allocation and tracks financial goals. Users can input their monthly income and expense categories to receive personalized budget recommendations and save multiple budget plans for future reference.

# Recent Changes

**September 9, 2025**: Complete redesign of the front page (index.html) with modern, professional UI featuring:
- Modern hero section with gradient background and clear call-to-action buttons
- Professional navigation bar with proper Flask route links
- Feature grid showcasing key app capabilities with icons
- Statistics section highlighting app benefits
- Mobile-responsive design with CSS Grid and Flexbox
- Enhanced typography using modern font stack
- Proper routing functionality - buttons now correctly link to Flask routes (/budget, /dashboard)
- Added Font Awesome icons for visual enhancement

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
The application uses a traditional server-side rendered architecture with Flask templates and vanilla JavaScript for client-side interactions. The frontend consists of three main pages: a landing page (index.html), budget creation form (budget.html), and dashboard for viewing saved budgets (dashboard.html). CSS styling uses custom properties for consistent theming with a green color scheme representing financial growth.

## Backend Architecture
Built on Flask (Python web framework) with a simple file-based data persistence model. The main application logic is contained in main.py with routes for:
- Static page serving (index route)
- Budget creation and processing (budget route with GET/POST methods)
- JSON API responses for form submissions

The budget processing includes validation, AI suggestion generation, and data persistence to a JSON file.

## Data Storage
Uses a simple JSON file (budgets.json) for data persistence instead of a traditional database. Each budget entry contains income, allocation breakdown (needs/wants/savings), custom goals, and generated suggestions. This approach provides simplicity for a personal finance tool without complex relational data requirements.

## Budget Logic Engine
Implements the 50/30/20 budgeting rule as the core financial framework:
- 50% of income allocated to needs (essentials)
- 30% for wants (discretionary spending)
- 20% for savings and debt repayment

The suggestion engine analyzes user input against these percentages and provides specific recommendations for optimization.

## Form Processing and Validation
Client-side JavaScript handles form submission with async/await patterns for API communication. Server-side validation ensures proper numeric input formatting and handles errors gracefully with JSON error responses.

# External Dependencies

## Python Libraries
- **Flask**: Web framework for routing, templating, and HTTP request handling
- **pdfkit**: PDF generation capability (included but not actively used in current implementation)

## Frontend Libraries
- **Font Awesome**: Icon library loaded via CDN for enhanced UI elements
- **Vanilla JavaScript**: No additional frontend frameworks, using native browser APIs for form handling and DOM manipulation

## Development Environment
- **Python 3.x**: Runtime environment
- **File System**: JSON file-based storage eliminating need for database setup
- **Static Assets**: CSS and JavaScript served directly through Flask's static file handling

The application is designed to be lightweight and self-contained, avoiding complex external service dependencies while maintaining full functionality for personal budget management.