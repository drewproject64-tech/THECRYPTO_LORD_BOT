"""Educational Telegram bot. No trading, payments or external redirects."""
import logging
import os

from telegram import BotCommand, ReplyKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

NAME = "THE LORD OF CRYPTO"
USERNAME = "THECRYPTO_LORD_BOT"
ABOUT = "Learn crypto basics, explore blockchain terms and test your knowledge with quizzes."
DESCRIPTION = (
    "Explore cryptocurrency and blockchain fundamentals through short lessons, "
    "a practical glossary and interactive quizzes with explanations. Learn about "
    "wallets, network fees, digital asset risks and online security. Free educational "
    "content only; no trading signals, investment recommendations or transactions."
)
WELCOME = (
    "Welcome to THE LORD OF CRYPTO!\n\n"
    "Explore cryptocurrency fundamentals, discover blockchain terminology "
    "and test your knowledge with interactive quizzes.\n\n"
    "Select an option below to get started. Tap Lessons or Glossary again "
    "to see the next entry."
)
LESSON, GLOSSARY, QUIZ = "📚 Crypto Lessons", "📖 Crypto Glossary", "🧠 Crypto Quiz"
MENU = ReplyKeyboardMarkup([[LESSON], [GLOSSARY], [QUIZ]], resize_keyboard=True)

LESSONS = [
    ("What is cryptocurrency?", "Cryptocurrency is a digital asset recorded on a network. Bitcoin uses a public ledger maintained by participants rather than a central bank. Not every cryptocurrency works the same way, and prices can fluctuate sharply."),
    ("How blockchains work", "A blockchain links batches of records using cryptographic hashes. Network participants follow rules to agree on valid transactions. Public blockchains let people inspect records, but addresses are not necessarily anonymous."),
    ("Bitcoin and Ethereum", "Bitcoin is a network for transferring and recording bitcoin. Ethereum also supports programmable smart contracts. Both use network fees, and neither guarantees that a digital asset will retain its value."),
    ("Wallets and keys", "A wallet manages keys used to authorize transactions. A public address can receive assets; a private key or recovery phrase can grant control. Never share recovery phrases or private keys, including with this bot."),
    ("Network fees", "Transaction fees vary by network, demand and transaction details. Sending an asset over the wrong network or to the wrong address can cause loss. Review network and address information carefully."),
    ("Stablecoins", "Stablecoins aim to track a reference asset such as a currency. They can lose their peg, and their backing, redemption rules and issuer risks differ. A stable target does not mean a guaranteed value."),
    ("Smart contracts", "A smart contract is code executed under a blockchain's rules. It can automate digital interactions, but bugs, malicious approvals and flawed design can lead to irreversible loss."),
    ("Security and scams", "Be cautious of impersonation, unsolicited offers, fake support accounts and promises of guaranteed returns. Use strong unique passwords and appropriate multi-factor authentication. Never enter a recovery phrase into an unfamiliar site."),
    ("Volatility and liquidity", "Volatility measures price changes over time. Liquidity describes how easily an asset can be exchanged without materially moving its price. Both can change rapidly, and losses may be substantial."),
    ("Reading market information", "Market capitalization is price multiplied by circulating supply, not a measure of cash available to withdraw. Trading volume and prices vary by venue. Check timestamps, sources and definitions before interpreting market data."),
]
TERMS = [
    ("Blockchain", "A shared ledger whose records are linked cryptographically."),
    ("Bitcoin (BTC)", "The native asset of the Bitcoin network."),
    ("Ethereum (ETH)", "Ethereum is a programmable blockchain; ether (ETH) is its native asset."),
    ("Wallet", "Software or hardware that manages keys used to authorize transactions."),
    ("Private key", "Secret cryptographic information used to authorize actions. Never disclose it."),
    ("Recovery phrase", "A sequence of words that can restore certain wallets. Keep it confidential and securely backed up."),
    ("Public address", "An identifier used to receive assets on a compatible network."),
    ("Gas", "A measure of computation used to determine fees on certain networks."),
    ("Hash", "A fixed-size output derived from input data by a cryptographic function."),
    ("Consensus", "Rules and processes used by network participants to agree on valid records."),
    ("Smart contract", "Code that runs under the rules of a blockchain."),
    ("Stablecoin", "A digital asset designed to track a reference value; it can lose that target."),
    ("Market capitalization", "An asset's unit price multiplied by its circulating supply."),
    ("Liquidity", "The ability to exchange an asset without materially affecting its price."),
    ("Volatility", "The magnitude of price fluctuations over time."),
    ("Phishing", "Deception intended to obtain sensitive information or unauthorized access."),
    ("Custody", "Responsibility for safeguarding and controlling assets or their keys."),
    ("Confirmation", "Evidence that a transaction has been included in a blockchain, with finality depending on the network."),
]
QUESTIONS = [
    ("What does a wallet primarily manage?", ("Blockchain servers", "Cryptographic keys", "Guaranteed returns"), "B", "Wallets manage keys that authorize transactions."),
    ("Which information must remain private?", ("Recovery phrase", "Public receiving address", "Network name"), "A", "A recovery phrase can grant access to a wallet."),
    ("What can affect network fees?", ("The color of a wallet", "A user's display name", "Network demand"), "C", "Network demand and transaction details can affect fees."),
    ("What does a stablecoin aim to do?", ("Track a reference value", "Guarantee profits", "Remove all risk"), "A", "Stablecoins target a reference value but can lose their peg."),
    ("What is a smart contract?", ("A guaranteed investment", "Code executed under blockchain rules", "A password manager"), "B", "Smart contracts are programs and can contain bugs."),
    ("What is market capitalization commonly calculated from?", ("Fees alone", "Number of wallets", "Price times circulating supply"), "C", "Market capitalization is price multiplied by circulating supply."),
    ("What is phishing?", ("An attempt to steal information through deception", "A network fee", "A type of consensus"), "A", "Phishing often uses impersonation or deceptive links."),
    ("Does a public blockchain make all users anonymous?", ("Always", "Not necessarily", "Only on weekends"), "B", "Public addresses can sometimes be linked to real-world identities."),
    ("What does volatility describe?", ("The size of a recovery phrase", "The number of blocks", "Price fluctuations"), "C", "Volatility describes the magnitude of price changes."),
    ("Can a blockchain transaction sent to the wrong address be easily reversed?", ("Usually not", "Always", "Automatically"), "A", "Many blockchain transactions are irreversible once finalized."),
]

async def post_init(app: Application) -> None:
    me = await app.bot.get_me()
    if (me.username or "").casefold() != USERNAME.casefold():
        raise RuntimeError("BOT_TOKEN belongs to a different bot; check your environment.")
    await app.bot.set_my_name(NAME)
    await app.bot.set_my_short_description(ABOUT)
    await app.bot.set_my_description(DESCRIPTION)
    await app.bot.set_my_commands([
        BotCommand("start", "Open the main menu"),
        BotCommand("help", "How to use the bot"),
        BotCommand("lessons", "Read the next lesson"),
        BotCommand("glossary", "Explore the next crypto term"),
        BotCommand("quiz", "Start or continue a quiz"),
    ])
    logging.info("Bot profile and commands configured")

async def say(update: Update, text: str) -> None:
    if update.effective_message:
        await update.effective_message.reply_text(text, reply_markup=MENU)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data.pop("quiz", None)
    await say(update, WELCOME)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await say(update, "Choose Crypto Lessons or Crypto Glossary and tap again for the next entry. Choose Crypto Quiz and type A, B or C to answer. Use /start to return to the menu. Content is educational only. Never share wallet secrets or personal information.")

async def show_entry(update: Update, context: ContextTypes.DEFAULT_TYPE, key: str, entries: list, heading: str) -> None:
    context.user_data.pop("quiz", None)
    index = context.user_data.get(key, 0) % len(entries)
    title, body = entries[index]
    context.user_data[key] = (index + 1) % len(entries)
    await say(update, f"{heading} {index + 1}/{len(entries)}\n\n{title}\n\n{body}\n\nTap the same button for the next entry.")

async def lessons(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await show_entry(update, context, "lesson_index", LESSONS, "📚 Lesson")

async def glossary(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await show_entry(update, context, "term_index", TERMS, "📖 Term")

def question_text(index: int) -> str:
    question, choices, _, _ = QUESTIONS[index]
    options = "\n".join(f"{letter}. {choice}" for letter, choice in zip("ABC", choices))
    return f"🧠 Question {index + 1}/{len(QUESTIONS)}\n\n{question}\n{options}\n\nType A, B or C."

async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    state = context.user_data.setdefault("quiz", {"index": 0, "score": 0})
    await say(update, question_text(state["index"]))

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (update.effective_message.text or "").strip()
    if text == LESSON:
        await lessons(update, context)
    elif text == GLOSSARY:
        await glossary(update, context)
    elif text == QUIZ:
        await quiz(update, context)
    elif (state := context.user_data.get("quiz")) is not None:
        answer = text.upper()
        if answer not in {"A", "B", "C"}:
            await say(update, "Please type A, B or C to answer.\n\n" + question_text(state["index"]))
            return
        _, _, correct, explanation = QUESTIONS[state["index"]]
        state["score"] += int(answer == correct)
        state["index"] += 1
        feedback = ("Correct!" if answer == correct else f"The correct answer is {correct}.") + "\n" + explanation
        if state["index"] == len(QUESTIONS):
            result = f"\n\nQuiz complete! Score: {state['score']}/{len(QUESTIONS)}. Tap Crypto Quiz to try again."
            context.user_data.pop("quiz", None)
        else:
            result = "\n\n" + question_text(state["index"])
        await say(update, feedback + result)
    else:
        await say(update, "Choose one of the three buttons below, or use /help.")

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await say(update, "Command not recognized. Use /start to open the menu or /help for instructions.")

async def on_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    # Avoid logging request URLs, credentials, or user messages.
    logging.warning("Telegram handler error: %s", type(context.error).__name__)

def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
    token = os.environ.get("BOT_TOKEN", "").strip()
    if not token:
        raise SystemExit("Set BOT_TOKEN in your environment before starting.")
    app = Application.builder().token(token).post_init(post_init).build()
    for name, handler in [("start", start), ("help", help_command), ("lessons", lessons), ("glossary", glossary), ("quiz", quiz)]:
        app.add_handler(CommandHandler(name, handler, filters=filters.ChatType.PRIVATE))
    app.add_handler(MessageHandler(filters.ChatType.PRIVATE & filters.COMMAND, unknown))
    app.add_handler(MessageHandler(filters.ChatType.PRIVATE & filters.TEXT & ~filters.COMMAND, handle_text))
    app.add_error_handler(on_error)
    app.run_polling(allowed_updates=["message"], drop_pending_updates=False, bootstrap_retries=3)

if __name__ == "__main__":
    main()
