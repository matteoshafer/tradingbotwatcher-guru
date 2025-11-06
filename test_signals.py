"""
Test script to demonstrate signal detection and analysis.
This script shows how the bot would respond to different signals.
"""
import logging
from signal_monitor import SignalAnalyzer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def test_signals():
    """Test various signals to demonstrate bot behavior."""
    
    # Configure keywords
    sell_keywords = ['tariffs', 'tariff', 'tax', 'regulation', 'ban', 'prohibition', 'restriction']
    buy_keywords = ['adoption', 'institutional', 'partnership', 'bullish', 'rally']
    
    analyzer = SignalAnalyzer(sell_keywords, buy_keywords)
    
    # Test signals
    test_cases = [
        {
            'content': 'Just heard about new tariffs on crypto imports!',
            'source': 'watcher_guru',
            'id': 'test_1'
        },
        {
            'content': 'Major bank announces institutional Bitcoin adoption!',
            'source': 'watcher_guru',
            'id': 'test_2'
        },
        {
            'content': 'Government proposes complete ban on cryptocurrency trading',
            'source': 'watcher_guru',
            'id': 'test_3'
        },
        {
            'content': 'Price rally continues as more institutions join the market',
            'source': 'watcher_guru',
            'id': 'test_4'
        },
        {
            'content': 'Regulation update: New tax rules for crypto assets',
            'source': 'watcher_guru',
            'id': 'test_5'
        }
    ]
    
    logger.info("=" * 60)
    logger.info("Testing Signal Detection")
    logger.info("=" * 60)
    
    for signal in test_cases:
        logger.info(f"\nTesting signal: '{signal['content']}'")
        recommendation = analyzer.analyze(signal)
        
        if recommendation:
            logger.info(f"→ RECOMMENDATION: {recommendation['action']}")
            logger.info(f"→ Intensity: {recommendation['intensity']}")
            logger.info(f"→ Keyword detected: {recommendation['keyword']}")
            
            if recommendation['action'] == 'SELL':
                if recommendation['intensity'] == 'IMMEDIATE':
                    logger.warning("⚠️  SELL IMMEDIATELY - This is a high-priority sell signal!")
                else:
                    logger.warning("⚠️  SELL - Moderate priority signal")
            elif recommendation['action'] == 'BUY':
                logger.info("✓ BUY signal detected")
        else:
            logger.info("→ No action required")
    
    logger.info("\n" + "=" * 60)
    logger.info("Test complete!")
    logger.info("=" * 60)


if __name__ == '__main__':
    test_signals()

