"""
Signal monitoring module for Watcher Guru and alternative sources.
"""
import requests
import tweepy
import time
from typing import List, Dict, Optional
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class WatcherGuruMonitor:
    """Monitor Watcher Guru for trading signals."""
    
    def __init__(self, api_key: str, api_url: str):
        self.api_key = api_key
        self.api_url = api_url
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        })
    
    def fetch_signals(self, limit: int = 10) -> List[Dict]:
        """Fetch recent signals from Watcher Guru."""
        try:
            # This is a placeholder - replace with actual Watcher Guru API endpoint
            response = self.session.get(f'{self.api_url}/signals', params={'limit': limit})
            response.raise_for_status()
            return response.json().get('signals', [])
        except Exception as e:
            logger.error(f"Error fetching signals: {e}")
            return []
    
    def check_signal(self, signal: Dict) -> Optional[str]:
        """Check if signal contains actionable information."""
        content = signal.get('content', '').lower()
        
        # Check for sell signals
        sell_keywords = ['tariffs', 'tariff', 'tax', 'regulation', 'ban']
        for keyword in sell_keywords:
            if keyword in content:
                return 'SELL'
        
        # Check for buy signals
        buy_keywords = ['adoption', 'institutional', 'partnership', 'bullish']
        for keyword in buy_keywords:
            if keyword in content:
                return 'BUY'
        
        return None


class TwitterSignalMonitor:
    """Monitor Twitter for trading signals (alternative source)."""
    
    def __init__(self, bearer_token: str):
        self.bearer_token = bearer_token
        self.client = tweepy.Client(bearer_token=bearer_token)
    
    def fetch_recent_tweets(self, username: str = 'watcherguru', limit: int = 10) -> List[Dict]:
        """Fetch recent tweets from a specified account."""
        try:
            user = self.client.get_user(username=username)
            if not user.data:
                return []
            
            tweets = self.client.get_users_tweets(
                user.data.id,
                max_results=limit,
                tweet_fields=['created_at', 'text']
            )
            
            return [
                {
                    'id': tweet.id,
                    'content': tweet.text,
                    'timestamp': tweet.created_at.isoformat() if tweet.created_at else datetime.now().isoformat(),
                    'source': 'twitter'
                }
                for tweet in tweets.data
            ]
        except Exception as e:
            logger.error(f"Error fetching tweets: {e}")
            return []


class SignalAnalyzer:
    """Analyze signals and generate trading recommendations."""
    
    def __init__(self, sell_keywords: List[str], buy_keywords: List[str]):
        self.sell_keywords = sell_keywords
        self.buy_keywords = buy_keywords
    
    def analyze(self, signal: Dict) -> Optional[Dict]:
        """Analyze a signal and return a recommendation."""
        content = signal.get('content', '').lower()
        timestamp = signal.get('timestamp', datetime.now().isoformat())
        signal_id = signal.get('id', 'unknown')
        
        # Check for sell signals
        for keyword in self.sell_keywords:
            if keyword in content:
                logger.warning(f"SELL signal detected: '{keyword}' in signal {signal_id}")
                return {
                    'action': 'SELL',
                    'intensity': 'IMMEDIATE' if keyword in ['tariffs', 'ban'] else 'HIGH',
                    'keyword': keyword,
                    'signal': signal,
                    'timestamp': timestamp
                }
        
        # Check for buy signals
        for keyword in self.buy_keywords:
            if keyword in content:
                logger.info(f"BUY signal detected: '{keyword}' in signal {signal_id}")
                return {
                    'action': 'BUY',
                    'intensity': 'MEDIUM',
                    'keyword': keyword,
                    'signal': signal,
                    'timestamp': timestamp
                }
        
        return None
    
    def should_execute_immediately(self, recommendation: Dict) -> bool:
        """Determine if recommendation should be executed immediately."""
        if recommendation['action'] == 'SELL' and recommendation['intensity'] == 'IMMEDIATE':
            return True
        return False


class SignalMonitor:
    """Main signal monitoring orchestrator."""
    
    def __init__(self, config):
        self.config = config
        self.analyzer = SignalAnalyzer(config.SELL_KEYWORDS, config.BUY_KEYWORDS)
        
        # Initialize monitors
        self.watcher_guru = None
        if config.WATCHER_GURU_API_KEY:
            self.watcher_guru = WatcherGuruMonitor(config.WATCHER_GURU_API_KEY, config.WATCHER_GURU_API_URL)
        
        self.twitter = None
        if config.TWITTER_BEARER_TOKEN:
            self.twitter = TwitterSignalMonitor(config.TWITTER_BEARER_TOKEN)
        
        # Check if we should use mock signals (no API keys)
        self.use_mock = not config.WATCHER_GURU_API_KEY and not config.TWITTER_BEARER_TOKEN
        if self.use_mock:
            try:
                from mock_signals import MockSignalGenerator
                self.mock_generator = MockSignalGenerator()
                logger.info("No API keys configured - using MOCK SIGNALS mode")
            except ImportError:
                logger.error("mock_signals module not found")
                self.mock_generator = None
        else:
            self.mock_generator = None
        
        self.processed_signals = set()
    
    def monitor(self, duration: Optional[int] = None) -> List[Dict]:
        """Monitor for signals and return recommendations."""
        recommendations = []
        start_time = time.time()
        
        logger.info("Starting signal monitoring...")
        
        # If using mock signals, generate one immediately
        if self.use_mock and self.mock_generator:
            signal = self.mock_generator.generate_random_signal()
            signal_id = f"mock_{signal.get('id', 'unknown')}"
            if signal_id not in self.processed_signals:
                logger.info(f"📨 Mock signal: {signal.get('content', 'N/A')}")
                self.processed_signals.add(signal_id)
                recommendation = self.analyzer.analyze(signal)
                if recommendation:
                    recommendations.append(recommendation)
            return recommendations
        
        while duration is None or (time.time() - start_time) < duration:
            # Check Watcher Guru
            if self.watcher_guru:
                signals = self.watcher_guru.fetch_signals(limit=5)
                for signal in signals:
                    signal_id = f"watcher_guru_{signal.get('id', 'unknown')}"
                    if signal_id not in self.processed_signals:
                        self.processed_signals.add(signal_id)
                        recommendation = self.analyzer.analyze(signal)
                        if recommendation:
                            recommendations.append(recommendation)
            
            # Check Twitter
            if self.twitter:
                tweets = self.twitter.fetch_recent_tweets(limit=5)
                for tweet in tweets:
                    signal_id = f"twitter_{tweet.get('id', 'unknown')}"
                    if signal_id not in self.processed_signals:
                        self.processed_signals.add(signal_id)
                        recommendation = self.analyzer.analyze(tweet)
                        if recommendation:
                            recommendations.append(recommendation)
            
            # If no API configured, return empty (already handled above)
            if not self.watcher_guru and not self.twitter:
                break
            
            # Sleep before next check
            time.sleep(60)  # Check every minute
        
        return recommendations

