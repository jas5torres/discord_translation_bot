#Discord Translation Bot

##Project Overview
A Discord bot that allows users to translate a selected message into their preferred language. Users can svae a language preference and switch between the orginal text and its translated version.

###Features
- Translate Selected Message into preferred language
- Save and Update user language preference
- Retrieve saved language preferences
- View the orginal text alongside the translated text
- Privately switch between the original text and translated text
- Log translation requests in the database

##Discord Commands
|Command | Description|
|---|---|
|'/translate' |Translate user message into preferred language.|
|'/set_language' | Save or update user's preferred language.|
|'/my_language' | Display the user's current saved language.|

##Technology

- Python
- discord.py
- MyMemory Translation API
- SQLite

##Dev Environment
- Python 3.14.2
- Visual Studio Code
- Git 
- Git Hub
- CircleCI

##Installation and Set Up
1. Clone the GitHub repository
2. Go to the project directory
3. Create a Python Virtual Environment
4. Activate the virtual environment
5. Install required dependencies
6. Create a '.env' file or configure 'DISCORD_BOT_TOKEN' environment variable
7. Add your Discord bot token to environment variable

###Install Dependencies
In Powershell
pip install -r requirements.txt

#Run Bot
python bot.py


#Project Status
- Version 1: Development
- Active development Branch: 'feature/translation'

#Automated Testing

The Discord Translation project includes automate tests to make sure the database and translation function correctly.

The tests include:
- 5 Database Tests
- 3 Concurrency Tests
- 5 Translation API Tests

Note: All tests are included

#Run Automated Tests

To run the automated tests,

In the powershell run, 
python -m unittest discover -v


#Future Improvements for Version 2
 
 The Discord Translation Bit has potential improvements:

 - Cloud hosting to keep bot running 24/7
 - Integration with a persistent hosted database
 - Switch from SQLite to PostgreSQL