"""
Mock signal generator for testing without API keys.
This simulates Watcher Guru signals to test your bot.
"""
import random
import time
from datetime import datetime
from typing import Dict, List


class MockSignalGenerator:
    """Generates random mock trading signals for testing."""
    
    def __init__(self):
        self.sell_signal_phrases = [
            "New tariffs announced on cryptocurrency imports",
            "Government proposes complete ban on crypto trading",
            "Regulatory crackdown on Bitcoin expected",
            "Tax authorities targeting crypto investors",
            "Major restrictions on cryptocurrency announced",
            "Prohibition of crypto mining in key jurisdictions",
            "New regulations limit cryptocurrency trading",
            "Tariffs on digital assets announced",
            "Tax rules for crypto assets updated",
            "Regulatory ban proposed on Bitcoin trading"
        ]
        
        self.buy_signal_phrases = [
            "Major bank announces institutional Bitcoin adoption",
            "Large corporation partners with crypto exchange",
            "Bullish rally continues as institutions join",
            "Price surge as adoption accelerates",
            "Partnership announcement drives Bitcoin higher",
            "Institutional buyers enter the market",
            "Major adoption news boosts crypto prices",
            "Bullish sentiment as adoption grows",
            "Rally continues with new partnerships",
            "Institutional investment drives adoption"
        ]
        
        self.neutral_phrases = [
            "Bitcoin price remains stable",
            "Market movements are minimal today",
            "No significant news affecting crypto",
            "Technical analysis suggests sideways movement",
            "Trading volume is normal"
        ]
    
    def generate_random_signal(self) -> Dict:
        """Generate a random signal for testing."""
        signal_type = random.choice(['SELL', 'BUY', 'NEUTRAL'])
        
        if signal_type == 'SELL':
            phrase = random.choice(self.sell_signal_phrases)
            keywords = ['tariffs', 'ban', 'regulation', 'ban', 'tax']
        elif signal_type == 'BUY':
            phrase = random.choice(self.buy_signal_phrases)
            keywords = ['adoption', 'institutional', 'partnership', 'bullish', 'rally']
        else:
            phrase = random.choice(self.neutral_phrases)
            keywords = []
        
        return {
            'id': f"mock_{int(time.time())}_{random.randint(1000, 9999)}",
            'content': phrase,
            'timestamp': datetime.now().isoformat(),
            'source': 'mock',
            'type': signal_type
        }
    
    def generate_test_scenario(self, scenario: str) -> List[Dict]:
        """Generate a specific test scenario."""
        scenarios = {
            'tariff_sell': [
                {
                    'id': 'test_tariff',
                    'content': 'Just heard about new tariffs on cryptocurrency imports! SELL NOW!',
                    'timestamp': datetime.now().isoformat(),
                    'source': 'mock',
                    'type': 'SELL'
                }
            ],
            'buy_cycle': [
                {
                    'id': 'test_adoption',
                    'content': 'Major bank announces institutional Bitcoin adoption program',
                    'timestamp': datetime.now().isoformat(),
                    'source': 'mock',
                    'type': 'BUY'
                },
                {
                    'id': 'test_partnership',
                    'content': 'Major corporation partners with crypto exchange for payments',
                    'timestamp': datetime.now().isoformat(),
                    'source': 'mock',
                    'type': 'BUY'
                },
                {
                    'id': 'test_bullish',
                    'content': 'Bullish rally continues as more institutions join market',
                    'timestamp': datetime.now().isoformat(),
                    'source': 'mock',
                    'type': 'BUY'
                }
            ],
            'buy_then_sell': [
                {
                    'id': 'test_buy1',
                    'content': 'Institutional adoption drives Bitcoin higher',
                    'timestamp': datetime.now().isoformat(),
                    'source': 'mock',
                    'type': 'BUY'
                },
                {
                    'id': 'test_buy2',
                    'content': 'Partnership announcement boosts crypto prices',
                    'timestamp': datetime.now().isoformat(),
                    'source': 'mock',
                    'type': 'BUY'
                },
                {
                    'id': 'test_sell',
                    'content': 'Government announces tariffs on crypto - SELL IMMEDIATELY!',
                    'timestamp': datetime.now().isoformat(),
                    'source': 'mock',
                    'type': 'SELL'
                }
            ]
        }
        
        return scenarios.get(scenario, [self.generate_random_signal()])


def get_free_api_info():
    """Information about free API keys."""
    
    print("=" * 70)
    print("HOW TO GET FREE API KEYS")
    print("=" * 70)
    print()
    
    print("1. TWITTER API (for monitoring Watcher Guru's tweets)")
    print("   - Go to: https://developer.twitter.com/en/portal/dashboard")
    print("   - Sign up for a free developer account")
    print("   - Create a new app")
    print("   - Get your Bearer Token")
    print("   - Free tier: 1,500 requests/month (plenty for testing)")
    print()
    
    print("2. WATCHER GURU API")
    print("   - Check: https://watcher.guru")
    print("   - Look for API documentation")
    print("   - May have free tier for personal use")
    print()
    
    print("3. BINANCE API (for live trading - not needed for paper trading)")
    print("   - Go to: https://www.binance.com/en/my/settings/api-management")
    print("   - Create API key with SPOT trading only")
    print("   - NEVER give withdrawal permissions!")
    print("   - Free to create")
    print()
    
    print("=" * 70)
    print("OPTION: Use mock signals (NO API KEY NEEDED)")
    print("=" * 70)
    print()
    print("You can test the bot WITHOUT any API keys using mock signals:")
    print("  python test_mock_bot.py")
    print()
    print("This will:")
    print("  - Generate random buy/sell signals")
    print("  - Test your trading logic")
    print("  - Use your $1M paper trading account")
    print("  - No external API needed!")
    print("=" * 70)


if __name__ == '__main__':
    get_free_api_info()


