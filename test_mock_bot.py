"""
Test the bot with mock signals - no API keys needed!
This simulates Watcher Guru signals and shows how your bot responds.
"""
import time
import logging
from config import Config
from mock_signals import MockSignalGenerator
from signal_monitor import SignalAnalyzer
from trading_engine import TradingEngine

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def test_mock_bot():
    """Run the bot with mock signals."""
    
    # Setup
    config = Config()
    config.MAX_POSITION_SIZE = 1_000_000  # $1M starting balance
    
    generator = MockSignalGenerator()
    analyzer = SignalAnalyzer(config.SELL_KEYWORDS, config.BUY_KEYWORDS)
    trading_engine = TradingEngine(config)
    
    logger.info("=" * 70)
    logger.info("MOCK BOT TEST - No API Keys Needed!")
    logger.info("=" * 70)
    logger.info("This will simulate Watcher Guru signals and trade with $1M")
    logger.info("=" * 70)
    
    # Show initial status
    trading_engine.paper_account.print_status()
    
    # Run predefined scenarios
    scenarios = ['buy_cycle', 'buy_then_sell']
    
    for scenario_name in scenarios:
        logger.info(f"\n{'='*70}")
        logger.info(f"Running scenario: {scenario_name}")
        logger.info(f"{'='*70}\n")
        
        signals = generator.generate_test_scenario(scenario_name)
        
        for signal in signals:
            logger.info(f"\n📨 Received signal: '{signal['content']}'")
            
            # Analyze signal
            recommendation = analyzer.analyze(signal)
            
            if recommendation:
                logger.info(f"✓ Action: {recommendation['action']}")
                logger.info(f"✓ Intensity: {recommendation['intensity']}")
                
                # Execute trade
                trading_engine.handle_signal(recommendation)
                
                # Show status
                trading_engine.paper_account.print_status()
                
                # Wait a bit
                time.sleep(2)
            else:
                logger.info("→ No action required (neutral signal)")
                time.sleep(1)
        
        # Show final status after scenario
        logger.info(f"\n{'='*70}")
        logger.info(f"Scenario {scenario_name} complete")
        logger.info(f"{'='*70}")
        trading_engine.paper_account.print_status()
        time.sleep(2)
    
    # Random signals
    logger.info(f"\n{'='*70}")
    logger.info("Now generating random signals...")
    logger.info(f"{'='*70}\n")
    
    for i in range(5):
        logger.info(f"\n--- Random Signal {i+1}/5 ---")
        signal = generator.generate_random_signal()
        logger.info(f"📨 Signal: '{signal['content']}'")
        
        recommendation = analyzer.analyze(signal)
        
        if recommendation:
            logger.info(f"✓ Action: {recommendation['action']}")
            trading_engine.handle_signal(recommendation)
            trading_engine.paper_account.print_status()
        else:
            logger.info("→ No action")
        
        time.sleep(2)
    
    # Final results
    logger.info("\n" + "=" * 70)
    logger.info("TEST COMPLETE - FINAL RESULTS")
    logger.info("=" * 70)
    
    stats = trading_engine.paper_account.get_total_value()
    logger.info(f"Total Value: ${stats['total_value']:,.2f}")
    logger.info(f"P/L: ${stats['pnl']:,.2f} ({stats['pnl_percent']:+.2f}%)")
    logger.info(f"Total Trades: {len(trading_engine.paper_account.trade_history)}")
    
    logger.info("\nTrade History:")
    for trade in trading_engine.paper_account.get_recent_trades(10):
        logger.info(f"  {trade['type']}: {trade.get('usdt_amount', 0):,.2f} USDT @ ${trade['price']:,.2f}")
    
    logger.info("\n" + "=" * 70)
    logger.info("You can now configure API keys if you want to monitor real signals")
    logger.info("Or keep using mock signals for testing!")
    logger.info("=" * 70)


if __name__ == '__main__':
    test_mock_bot()

