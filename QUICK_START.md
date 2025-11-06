# Quick Start Guide

## What You Get

**Paper Trading Bot with $1,000,000 starting balance!**
- Trade Bitcoin using virtual money
- No risk, no real money involved
- See how you would perform with real trading
- Monitor Watcher Guru signals automatically

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Test It Out

Run the test to see how the bot responds to signals:
```bash
python test_signals.py
```

Run the paper trading demo to see how trades work:
```bash
python test_paper_trading.py
```

### 3. Start Paper Trading!

The bot automatically uses paper trading with $1,000,000 starting balance:

```bash
python bot.py
```

**What the bot does:**
- Starts with $1,000,000 USDT in virtual money
- Monitors for Watcher Guru signals every minute
- Automatically BUYS Bitcoin when bullish signals detected (uses 15% of balance)
- Automatically SELLS all Bitcoin immediately when "tariffs" or "ban" detected
- Shows your balance, P/L, and trade history after each trade
- Saves everything to `paper_trading_data.json`

**Example scenarios:**
- Detects "tariffs" tweet → SELLS everything immediately! 🚨
- Detects "institutional adoption" → BUYS Bitcoin
- Detects "regulation" → SELLS all Bitcoin

## Account Status

The bot will show you:
```
======================================================================
PAPER TRADING ACCOUNT STATUS
======================================================================
USDT Balance:     $850,000.00
BTC Balance:      3.33333333 BTC
BTC Value:         $150,000.00
Total Value:       $1,000,000.00
Initial Balance:   $1,000,000.00
P/L:               $0.00 (+0.00%)
Total Trades:      5
======================================================================
```

## Signal Keywords

### Immediate SELL Signals
These trigger immediate sell actions:
- **tariffs** - e.g., "New tariffs on crypto imports"
- **ban** - e.g., "Government proposes complete ban"
- **tax** - e.g., "New tax rules for crypto assets"
- **regulation** - e.g., "New regulation update"

### BUY Signals
These trigger buy actions:
- **adoption** - e.g., "Major bank announces institutional Bitcoin adoption"
- **partnership** - e.g., "Major corporation partners with crypto exchange"
- **bullish** - e.g., "Market sentiment turns bullish"
- **rally** - e.g., "Price rally continues"

## Configure (Optional)

If you want to monitor real Watcher Guru signals, create a `.env` file:

```env
# Watcher Guru API (if available)
WATCHER_GURU_API_KEY=your_api_key

# OR use Twitter to monitor Watcher Guru's account
TWITTER_BEARER_TOKEN=your_twitter_bearer_token

# Trading Settings (already defaults to $1M)
MAX_POSITION_SIZE=1000000

# Signal Keywords (customize as needed)
SELL_KEYWORDS=tariffs,tariff,tax,regulation,ban
BUY_KEYWORDS=adoption,institutional,partnership,bullish
```

## Troubleshooting

**Issue**: "Missing required configuration"
- **Solution**: This is OK for paper trading! You don't need API keys to test.

**Issue**: Want to reset your account?
- **Solution**: Delete `paper_trading_data.json` and restart the bot

**Issue**: Want to change starting balance?
- **Solution**: Edit `MAX_POSITION_SIZE` in config.py or set it in `.env` file

## View Your Results

Check your trading history:
```bash
cat paper_trading_data.json
```

Or just look at the bot output - it shows your status after every trade!

## That's It!

You're now paper trading with $1,000,000. The bot will:
1. Monitor for signals
2. Make trades automatically
3. Show you updated balance and P/L
4. Save everything for later review

Enjoy testing your trading strategy risk-free! 🎉
