# THE LORD OF CRYPTO

Telegram: https://t.me/THECRYPTO_LORD_BOT

An English-language educational bot with three persistent keyboard buttons:
- Crypto Lessons: ten original introductory lessons.
- Crypto Glossary: eighteen definitions, shown one at a time.
- Crypto Quiz: ten multiple-choice questions, instant explanations and a final score.

Tap a lesson or glossary button repeatedly to advance. Type A, B or C during the quiz. /start opens the menu and cancels the active quiz. /help explains usage. Progress is held in process memory and resets on restart. The bot does not store user messages in a database, request wallet secrets, offer trading signals or redirect users.

## Local setup
1. Create or manage @THECRYPTO_LORD_BOT through @BotFather.
2. Use Python 3.12 and install dependencies: `pip install -r requirements.txt`.
3. Set BOT_TOKEN in your environment (do not commit it). For example, on Linux/macOS: `export BOT_TOKEN='your-token'`. The example environment file is a template only; it is not automatically loaded.
4. Run `python bot.py`.
5. Run offline unit tests with `python -m unittest discover -s tests`.

## Render deployment
Create a Python background worker from this repository (or use render.yaml as a Blueprint). The Blueprint selects a paid Starter worker; verify pricing before deploying. Build command: `pip install -r requirements.txt`. Start command: `python bot.py`. Add BOT_TOKEN as a secret environment variable. Keep exactly one running polling instance per token. No HTTP port or database is required.

## Bot profile and advertising
On startup the code verifies the token belongs to the expected username, then sets the bot name, short description (About), full description and command menu. Set an original profile photo through BotFather. If localized profile overrides were previously configured, review them in BotFather as well.

Test /start, /help, every button, repeated lesson/glossary taps, correct and incorrect quiz answers and final score on mobile and desktop before submitting an ad. The bot must remain online with consistent, genuine content. Do not use this educational destination to disguise unrelated services or replace the content to evade moderation. Telegram makes the final advertising decision.

Suggested ad: Explore cryptocurrency basics, blockchain terms and interactive quizzes with THE LORD OF CRYPTO. Learn directly in Telegram.

Official advertising guidelines: https://ads.telegram.org/guidelines
