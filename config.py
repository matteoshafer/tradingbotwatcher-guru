"""
Configuration management for the trading bot.
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Bot configuration loaded from environment variables."""
    
    # Watcher Guru Configuration
    WATCHER_GURU_API_KEY = os.getenv('WATCHER_GURU_API_KEY', '')
    WATCHER_GURU_API_URL = os.getenv('WATCHER_GURU_API_URL', 'https://api.watcher.guru')
    
    # Twitter Configuration (alternative signal source)
    TWITTER_BEARER_TOKEN = os.getenv('TWITTER_BEARER_TOKEN', '')
    TWITTER_API_KEY = os.getenv('TWITTER_API_KEY', '')
    TWITTER_API_SECRET = os.getenv('TWITTER_API_SECRET', '')
    TWITTER_ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN', '')
    TWITTER_ACCESS_TOKEN_SECRET = os.getenv('TWITTER_ACCESS_TOKEN_SECRET', '')
    
    # Exchange Configuration
    EXCHANGE_NAME = os.getenv('EXCHANGE_NAME', 'binance')
    EXCHANGE_API_KEY = os.getenv('EXCHANGE_API_KEY', '')
    EXCHANGE_API_SECRET = os.getenv('EXCHANGE_API_SECRET', '')
    EXCHANGE_PASSPHRASE = os.getenv('EXCHANGE_PASSPHRASE', '')
    
    # Trading Configuration
    TRADING_PAIR = os.getenv('TRADING_PAIR', 'BTC/USDT')
    MIN_TRADE_AMOUNT = float(os.getenv('MIN_TRADE_AMOUNT', '0.001'))
    MAX_POSITION_SIZE = float(os.getenv('MAX_POSITION_SIZE', '1000000'))  # Default $1M paper trading
    PAPER_TRADING = os.getenv('PAPER_TRADING', 'true').lower() == 'true'
    
    # Signal Keywords
    SELL_KEYWORDS = [kw.strip() for kw in os.getenv('SELL_KEYWORDS', 
        'tariffs,tariff,tax,regulation,ban,prohibition,restriction').split(',')]
    BUY_KEYWORDS = [kw.strip() for kw in os.getenv('BUY_KEYWORDS', 
        'adoption,institutional,partnership,bullish,rally').split(',')]
    
    # Bot Settings
    MONITOR_ONLY = os.getenv('MONITOR_ONLY', 'false').lower() == 'true'
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    @classmethod
    def validate(cls):
        """Validate that required configuration is present."""
        # For paper trading, we don't need API keys
        # The bot will use mock signals if no API keys are provided
        
        # Only validate if trying to do live trading
        if not cls.MONITOR_ONLY and not cls.PAPER_TRADING:
            missing = []
            if not cls.EXCHANGE_API_KEY or not cls.EXCHANGE_API_SECRET:
                missing.append('EXCHANGE_API_KEY and EXCHANGE_API_SECRET for live trading')
            
            if missing:
                raise ValueError(f"Missing required configuration: {', '.join(missing)}")
        
        return True

