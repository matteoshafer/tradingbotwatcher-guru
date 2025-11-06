#!/usr/bin/env python3
"""
Watcher Guru Bitcoin Trading Bot
Main entry point for the trading bot.
"""
import argparse
import logging
import sys
from config import Config
from signal_monitor import SignalMonitor
from trading_engine import TradingEngine

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


def main():
    """Main entry point for the trading bot."""
    parser = argparse.ArgumentParser(description='Watcher Guru Bitcoin Trading Bot')
    parser.add_argument('--monitor', action='store_true', 
                       help='Run in monitor-only mode (no trades will be executed)')
    parser.add_argument('--duration', type=int, default=0,
                       help='Run for specified duration in seconds (0 = infinite)')
    
    args = parser.parse_args()
    
    # Load configuration
    try:
        config = Config()
        if args.monitor:
            config.MONITOR_ONLY = True
        config.validate()
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        logger.info("Please ensure all required configuration is set in .env file")
        sys.exit(1)
    
    logger.info("=" * 60)
    logger.info("Watcher Guru Bitcoin Trading Bot")
    logger.info("=" * 60)
    logger.info(f"Mode: PAPER TRADING with ${config.MAX_POSITION_SIZE:,.0f}")
    logger.info(f"Trading Pair: {config.TRADING_PAIR}")
    logger.info(f"Sell Keywords: {', '.join(config.SELL_KEYWORDS)}")
    logger.info(f"Buy Keywords: {', '.join(config.BUY_KEYWORDS)}")
    logger.info("=" * 60)
    
    # Show initial account status
    import time
    time.sleep(1)
    
    # Initialize components
    try:
        monitor = SignalMonitor(config)
        trading_engine = TradingEngine(config)
        
        logger.info("Bot initialized successfully")
        logger.info("Starting signal monitoring...")
        logger.info("Press Ctrl+C to stop")
        
        # Show initial account status
        trading_engine.paper_account.print_status()
        
        duration = args.duration if args.duration > 0 else None
        check_interval = 30  # Check every 30 seconds for mock mode, 60 for real mode
        
        # If using mock mode, continuously generate signals
        if monitor.use_mock:
            logger.info("🔄 MOCK MODE: Will generate random signals continuously")
            logger.info("Check interval: every 30 seconds")
        else:
            logger.info("📡 REAL MODE: Monitoring actual sources")
            logger.info("Check interval: every 60 seconds")
        
        cycle = 0
        while True:
            try:
                cycle += 1
                logger.info(f"\n⏳ Cycle {cycle} - Checking for signals...")
                
                # Monitor for signals (or generate mock if no API keys)
                recommendations = monitor.monitor(duration=1)  # Just get current signals
                
                if recommendations:
                    for recommendation in recommendations:
                        logger.info(f"\n{'='*60}")
                        logger.info(f"New Signal Recommendation:")
                        logger.info(f"Action: {recommendation['action']}")
                        logger.info(f"Intensity: {recommendation['intensity']}")
                        logger.info(f"Keyword: {recommendation['keyword']}")
                        logger.info(f"Time: {recommendation['timestamp']}")
                        logger.info(f"{'='*60}\n")
                        
                        # Execute trade based on recommendation
                        trading_engine.handle_signal(recommendation)
                        
                        # Show updated account status after trade
                        trading_engine.paper_account.print_status()
                else:
                    logger.info(f"No actionable signals found in this cycle")
                
                # If using mock mode, generate new signal
                if monitor.use_mock and monitor.mock_generator:
                    logger.info("Generating next mock signal in 30 seconds...")
                
                # Wait before next check
                import time
                time.sleep(check_interval)
                
                if duration and cycle * check_interval >= duration:
                    break
                    
            except KeyboardInterrupt:
                logger.info("\nStopping bot...")
                break
            except Exception as e:
                logger.error(f"Error in main loop: {e}", exc_info=True)
                import time
                time.sleep(10)
        
        logger.info("Bot stopped")
        
    except Exception as e:
        logger.error(f"Failed to initialize bot: {e}", exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    main()

