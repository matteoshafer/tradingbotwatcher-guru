# Watcher Guru Bitcoin Trading Bot

An automated trading bot that monitors Watcher Guru signals to make buy/sell decisions for Bitcoin and other cryptocurrencies.

## Features

- **Paper Trading**: Trade with $1,000,000 in virtual money - no real risk!
- **Signal Monitoring**: Monitors Watcher Guru for real-time trading signals
- **Keyword-Based Trading**: Automatically executes trades based on signal keywords
- **Risk Management**: Built-in position sizing and trade limits (uses 15% of balance per trade)
- **Portfolio Tracking**: Real-time P/L tracking and balance updates
- **Configurable Signals**: Customizable buy/sell keywords and strategies

## Installation

1. Clone or download this project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and configure your settings
4. Add your Watcher Guru API credentials and exchange API keys

## Configuration

The `.env` file allows you to configure:
- Watcher Guru API credentials
- Exchange API keys (Binance, Coinbase, etc.)
- Trading pairs and position sizes
- Buy/sell keywords and signal interpretation

### Example Sell Signals
- "tariffs" - Triggers immediate sell
- "tax" - Triggers immediate sell  
- "regulation" - Triggers immediate sell
- "ban" - Triggers immediate sell

### Example Buy Signals
- "adoption" - Triggers buy signal
- "institutional" - Triggers buy signal
- "partnership" - Triggers buy signal
- "bullish" - Triggers buy signal

## Usage

The bot runs in **PAPER TRADING mode by default** - trading with $1,000,000 in virtual money!

Run the bot:
```bash
python bot.py
```

Test signal detection:
```bash
python test_signals.py
```

Test paper trading functionality:
```bash
python test_paper_trading.py
```

View your account status at any time - the bot will show your balance, P/L, and trade history after each signal.

## ⚠️ Disclaimer

**This bot is for educational purposes only.** Trading cryptocurrency carries significant risk. Always:
- Start with small test amounts
- Use paper trading first
- Never invest more than you can afford to lose
- Monitor the bot regularly
- Understand the risks involved

The authors are not responsible for any financial losses.

## License

MIT License

