"""
Test script to demonstrate paper trading functionality.
This simulates trading with $1,000,000 in virtual money.
"""
import logging
from trading_engine import TradingEngine
from config import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def test_paper_trading():
    """Test the paper trading functionality."""
    
    # Create config and trading engine
    config = Config()
    config.MAX_POSITION_SIZE = 1_000_000  # $1M starting balance
    
    trading_engine = TradingEngine(config)
    
    logger.info("=" * 60)
    logger.info("PAPER TRADING TEST")
    logger.info("=" * 60)
    
    # Show initial status
    trading_engine.paper_account.print_status()
    
    # Simulate some trades
    logger.info("\n📈 Simulating BUY signals...")
    
    # Buy 1: Institutional adoption
    recommendation1 = {
        'action': 'BUY',
        'intensity': 'MEDIUM',
        'keyword': 'institutional',
        'signal': {'content': 'Major bank announces institutional Bitcoin adoption'},
        'timestamp': '2024-01-15T10:00:00'
    }
    trading_engine.handle_signal(recommendation1)
    trading_engine.paper_account.print_status()
    
    # Buy 2: Partnership news
    recommendation2 = {
        'action': 'BUY',
        'intensity': 'MEDIUM',
        'keyword': 'partnership',
        'signal': {'content': 'Major corporation partners with crypto exchange'},
        'timestamp': '2024-01-16T14:30:00'
    }
    trading_engine.handle_signal(recommendation2)
    trading_engine.paper_account.print_status()
    
    # Sell 1: Tariffs news (IMMEDIATE)
    logger.info("\n📉 Simulating SELL signal (IMMEDIATE)...")
    recommendation3 = {
        'action': 'SELL',
        'intensity': 'IMMEDIATE',
        'keyword': 'tariffs',
        'signal': {'content': 'Just heard about new tariffs on crypto imports!'},
        'timestamp': '2024-01-17T09:15:00'
    }
    trading_engine.handle_signal(recommendation3)
    trading_engine.paper_account.print_status()
    
    # Show final results
    logger.info("\n" + "=" * 60)
    logger.info("FINAL RESULTS")
    logger.info("=" * 60)
    
    stats = trading_engine.paper_account.get_total_value()
    logger.info(f"Total Portfolio Value: ${stats['total_value']:,.2f}")
    logger.info(f"Profit/Loss: ${stats['pnl']:,.2f} ({stats['pnl_percent']:+.2f}%)")
    logger.info(f"Total Trades: {len(trading_engine.paper_account.trade_history)}")
    
    # Show trade history
    logger.info("\nRecent Trades:")
    for trade in trading_engine.paper_account.get_recent_trades(5):
        logger.info(f"  {trade['type']}: {trade.get('btc_amount', 0):.8f} BTC @ ${trade['price']:,.2f}")
    
    logger.info("\n" + "=" * 60)
    logger.info("Test Complete!")
    logger.info("=" * 60)


if __name__ == '__main__':
    test_paper_trading()

