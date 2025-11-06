# How the Bot Works (No API Keys Needed)

## Overview

The bot runs in **PAPER TRADING MODE** with $1,000,000 starting balance. It uses **MOCK SIGNALS** when no API keys are configured.

## Signal Generation (Automatic)

Every 30 seconds, the bot generates a random signal like:

### Sell Signals (Triggers SELL)
- "New tariffs announced on cryptocurrency"
- "Government proposes complete ban on crypto trading"
- "Tax authorities targeting crypto investors"
- "New regulations limit cryptocurrency trading"

### Buy Signals (Triggers BUY)
- "Major bank announces institutional Bitcoin adoption"
- "Large corporation partners with crypto exchange"
- "Bullish rally continues as institutions join"
- "Partnership announcement drives Bitcoin higher"

### Neutral Signals (No Action)
- "Market movements are minimal today"
- "No significant news affecting crypto"
- "Technical analysis suggests sideways movement"

## Trading Behavior

### On BUY Signals
- Automatically buys Bitcoin (15% of available balance)
- Shows updated balance after purchase
- Saves trade to history

### On SELL Signals  
- **IMMEDIATELY sells ALL Bitcoin holdings**
- Converts BTC back to USDT
- Shows updated balance after sale
- Perfect for "tariffs" type news!

## Continuous Operation

The bot runs in cycles:
```
Cycle 1: Generate signal → No action (neutral)
Cycle 2: Generate signal → SELL! (if bad news + have BTC)
Cycle 3: Generate signal → BUY! (if good news)
Cycle 4: Generate signal → No action (neutral)
... continues every 30 seconds ...
```

## Your Account Status

After each trade, you see:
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
Total Trades:      11
======================================================================
```

## Running the Bot

### Quick Test (2 minutes)
```bash
python bot.py --duration 120
```

### Long Run (continuous until you stop)
```bash
python bot.py
# Press Ctrl+C to stop
```

### Predefined Test Scenarios
```bash
python test_mock_bot.py
```

## Key Features

✅ **No API keys needed** - Uses mock signal generation  
✅ **$1M starting balance** - Realistic paper trading  
✅ **Automatic trading** - Buys and sells based on signals  
✅ **Risk management** - Only uses 15% of balance per buy  
✅ **Instant sells** - Triggers immediate sell on "tariffs", "tax", "ban"  
✅ **Progress tracking** - See P/L and trade history  
✅ **Persistent state** - Saves to `paper_trading_data.json`

## What Happens

1. Bot starts with $1,000,000 USDT
2. Every 30 seconds, generates a random signal
3. Analyzes signal for keywords (tariffs, adoption, etc.)
4. Executes trade if signal is actionable
5. Shows updated balance and P/L
6. Saves state for next run
7. Repeats until stopped

## Example Run

```
Cycle 1: "Bitcoin price remains stable" → No action
Cycle 2: "Tax authorities targeting crypto" → SELL! (no BTC, so skipped)
Cycle 3: "Institutional adoption announced" → BUY! (buys $150k BTC)
Cycle 4: "New tariffs on crypto" → SELL! (sells all BTC immediately)
Cycle 5: "Partnership news boosts price" → BUY! (buys $150k BTC)
...
```

The bot handles everything automatically!


