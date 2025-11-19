# Python Flask Note-Taking Web App

A modern, responsive web application for managing personal notes and to-do lists built with Flask and SQLite.

## Features

### 📝 Notes Management

- Create, read, update, and delete notes
- Rich text content support
- Timestamps for creation and modification
- Search and organize notes easily

### ✅ Todo Management

- Create and manage todo items
- Priority levels (High, Medium, Low)
- Mark todos as complete/incomplete
- Filter todos by status
- Delete completed or unwanted todos

### 🎨 User Interface

- Responsive Bootstrap design
- Modern, clean interface
- Mobile-friendly layout
- Interactive dashboard with statistics
- Color-coded priorities and status indicators

## Technology Stack

- **Backend**: Python Flask 3.0.0
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Bootstrap 5.3.2
- **Icons**: Font Awesome 6.4.0
- **Template Engine**: Jinja2

## Project Structure

```
test-app/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── notes_app.db           # SQLite database (created automatically)
├── static/
│   └── css/
│       └── style.css      # Custom CSS styles
├── templates/             # Jinja2 HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Dashboard
│   ├── notes.html        # Notes listing
│   ├── create_note.html  # Create note form
│   ├── edit_note.html    # Edit note form
│   ├── view_note.html    # View single note
│   ├── todos.html        # Todos listing
│   └── create_todo.html  # Create todo form
└── .github/
    └── copilot-instructions.md
```

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project**

   ```bash
   cd test-app
   ```

2. **Create and activate virtual environment**

   ```bash
   python -m venv .venv

   # On macOS/Linux:
   source .venv/bin/activate

   # On Windows:
   .venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**

   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your web browser
   - Navigate to: http://127.0.0.1:5000
   - Start creating notes and todos!

## Usage

### Dashboard

- View recent notes and pending todos
- Quick access to create new notes and todos
- Statistics overview

### Notes

- **Create**: Click "New Note" to create a note with title and content
- **View**: Click on any note to view its full content
- **Edit**: Use the edit button to modify existing notes
- **Delete**: Remove notes you no longer need

### Todos

- **Create**: Add new todos with descriptions and priority levels
- **Complete**: Mark todos as complete when finished
- **Filter**: View all, pending, or completed todos
- **Priority**: Assign High (red), Medium (yellow), or Low (gray) priorities

## API Endpoints

The application also provides REST API endpoints:

- `GET /api/notes` - Retrieve all notes as JSON
- `GET /api/todos` - Retrieve all todos as JSON

## Database Schema

### Notes Table

- `id` (Primary Key)
- `title` (String, 200 chars)
- `content` (Text)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### Todos Table

- `id` (Primary Key)
- `task` (String, 500 chars)
- `completed` (Boolean)
- `priority` (String: low/medium/high)
- `created_at` (DateTime)
- `completed_at` (DateTime, nullable)

## Development

### Running in Debug Mode

The application runs in debug mode by default, which provides:

- Auto-reload on code changes
- Detailed error messages
- Interactive debugger

### Customization

- Modify `static/css/style.css` for custom styling
- Edit templates in `templates/` directory for UI changes
- Add new routes in `app.py` for additional functionality

## Production Deployment

⚠️ **Important**: This application uses Flask's development server. For production deployment:

1. Use a production WSGI server like Gunicorn or uWSGI
2. Set `app.run(debug=False)`
3. Use environment variables for sensitive configuration
4. Consider using PostgreSQL or MySQL for the database
5. Set up proper logging and error handling

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions:

1. Check the console output for error messages
2. Ensure all dependencies are installed correctly
3. Verify Python version compatibility
4. Check that the virtual environment is activated

---

**Enjoy organizing your notes and todos! 📝✅**
