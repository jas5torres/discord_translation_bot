# Discord Translation Bot

## Project Overview
A Discord bot that allows users to translate a selected message into their preferred language. Users can save a language preference and switch between the original text and its translated version. Version 2 introduces a hosted PostgreSQL database to store user language preferences and translation request records, along with cloud hosting through ACL Clouds to keep the bot running continously.

### Features
- Translate Selected Message into preferred language
- Save and Update user language preference
- Retrieve saved language preferences
- View the original text alongside the translated text
- Privately switch between the original text and translated text
- Log translation requests in the database
- Store user preferences and translation records in a hosted PostgreSQL database

## Discord Commands
|Command | Description|
|---|---|
|'/translate' |Translate user message into preferred language.|
|'/set_language' | Save or update user's preferred language.|
|'/my_language' | Display the user's current saved language.|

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

## Installation and Set Up
1. Clone the GitHub repository
2. Go to the project directory
3. Create a Python Virtual Environment
4. Activate the virtual environment
5. Install required dependencies
6. Create a '.env' file or configure 'DISCORD_BOT_TOKEN' environment variable
7. Configure the following environment variables:
    - DISCORD_BOT_TOKEN = Your Discord bot token.
    - DATABASE_URL = Your PostgreSQL connection string.
8. Make sure the environment variables are configured before running the bot.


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

# Automated Testing

The Discord Translation project includes automate tests to make sure the database and translation function correctly.

The tests include:
- 5 SQLite database tests (Version 1)
- 5 PostgreSQL database tests (Version 2)

A total of 10 database tests have been completed successfully.

Note: All tests are included

# Run Automated Tests

To run the automated tests,

In the powershell run, 
python -m unittest discover -v


## Version 2 Improvements

Version 2 introduces several improvements to the Discord Translation Bot:

- Migrated from SQLite to a hosted PostgreSQL database.
- Integrated Prisma Database Platform for database management.
- Deployed the bot to ACL Clouds for continuous cloud hosting.
- Updated database operations to support PostgreSQL.
- Added automated PostgreSQL database tests.