# Flask Note-Taking App - Deployment Guide

## Environment Variables for Production

Set these in your deployment platform:

```
SECRET_KEY=your-super-secret-key-here
DATABASE_URL=your-database-url-here
FLASK_ENV=production
```

## Local Development

```bash
export FLASK_ENV=development
python app.py
```

## Production Deployment Files

- `Procfile` - Heroku process definition
- `runtime.txt` - Python version specification
- `requirements.txt` - Python dependencies

## Deployment Platforms

### Heroku

1. Create Heroku account with Student Pack benefits
2. Install Heroku CLI
3. Deploy from GitHub or CLI

### Railway

1. Connect GitHub repository
2. Auto-deploy on push
3. Add environment variables

### DigitalOcean

1. Use App Platform
2. Connect repository
3. Configure build settings
