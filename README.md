# Discord Translation Bot

## Project Overview
A Discord bot that allows users to translate a selected message into their preferred language. Users can save a language preference and switch between the original text and its translated version.

Version 2 introduces a hosted PostgreSQL database to store user language preferences and translation request records, along with cloud hosting through ACL Clouds to keep the bot running continously.

### Features
- Translate Selected Message into preferred language
- Save and Update user language preference
- Retrieve saved language preferences
- View the original text alongside the translated text
- Privately switch between the original text and translated text
- Log sucessful and failed translation requests in the database
- Store user preferences and translation records in a hosted PostgreSQL database

## Discord Commands
|Command | Description|
|---|---|
|'/translate' |Translate user message into preferred language.|
|'/set_language' | Save or update user's preferred language.|
|'/my_language' | Display the user's currently saved language.|

## Technology

- Python
- discord.py
- MyMemory Translation API
- SQLite (Version 1)
- PostgreSQL (Version 2)
- Prisma Database Platform
- psycopg (PostgreSQL database adapter)
- ACL Clouds (Cloud Hosting)
## Development Environment
- Python 3.14.2
- Visual Studio Code
- Git 
- GitHub
- CircleCI
- ACL Clouds

## Installation and Setup
1. Clone the GitHub repository
2. Navigate to the project directory
3. Create a Python Virtual Environment
4. Activate the virtual environment
5. Install required dependencies
6. Configure the following environment variables:
    - DISCORD_BOT_TOKEN = Your Discord bot token.
    - DATABASE_URL = Your PostgreSQL connection string.



### Install Dependencies
In Powershell
pip install -r requirements.txt

### Run Bot
python bot.py


# Project Status
- Version 1: Completed
- Version 2: Implemented and Deployed
- Active GitHub Branch: main
- Database: Hosted PostgreSQL
- Cloud Hosting: ACL Clouds
- Continuous Integration: CircleCI

# Automated Testing

The Discord Translation project includes automated tests to make sure the database and translation functionality work correctly.

The tests include:
- 5 SQLite database tests (Version 1)
- 5 PostgreSQL database tests (Version 2)
- 5 Translation functionality tests

A total of 15 database tests have been completed successfully.

# Run Automated Tests

To run the automated tests, open PowerShell and run:

python -m unittest discover -s tests -p "test*.py" -v

## Version 2 Improvements

Version 2 introduces several improvements to the Discord Translation Bot:

- Added PostgreSQL support alongside the original SQLite implementation
- Integrated Prisma Database Platform for database management.
- Deployed the bot to ACL Clouds for continuous cloud hosting.
- Updated database operations to support PostgreSQL.
- Added automated PostgreSQL database tests.
- Improvded translation handling through MyMemory API
- Updated CircleCI test discovery and PostgreSQL test configuration