"""
Trading engine for executing buy/sell orders based on signals.
"""
import ccxt
import logging
from typing import Dict, Optional
from decimal import Decimal, ROUND_DOWN
from paper_trading import PaperTradingAccount

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TradingEngine:
    """Handles trade execution on cryptocurrency exchanges or paper trading."""
    
    def __init__(self, config):
        self.config = config
        self.exchange = None
        self.monitor_only = config.MONITOR_ONLY
        self.paper_account = PaperTradingAccount(
            initial_balance=config.MAX_POSITION_SIZE,
            trading_pair=config.TRADING_PAIR
        )
        self.init_exchange()
    
    def init_exchange(self):
        """Initialize the exchange connection."""
        if self.monitor_only:
            logger.info("Running in MONITOR ONLY mode - no trades will be executed")
            return
        
        try:
            exchange_class = getattr(ccxt, self.config.EXCHANGE_NAME)
            
            self.exchange = exchange_class({
                'apiKey': self.config.EXCHANGE_API_KEY,
                'secret': self.config.EXCHANGE_API_SECRET,
                'enableRateLimit': True,
                'options': {
                    'defaultType': 'spot'
                }
            })
            
            # Add passphrase if needed (for some exchanges like Coinbase Pro)
            if self.config.EXCHANGE_PASSPHRASE:
                self.exchange.passphrase = self.config.EXCHANGE_PASSPHRASE
            
            logger.info(f"Exchange {self.config.EXCHANGE_NAME} initialized")
        except Exception as e:
            logger.error(f"Failed to initialize exchange: {e}")
            self.exchange = None
    
    def get_balance(self, currency: str = 'USDT') -> float:
        """Get current balance for a currency."""
        if currency == 'USDT':
            return self.paper_account.usdt_balance
        elif currency == 'BTC':
            return self.paper_account.btc_balance
        else:
            return 0.0
    
    def get_position_size(self, action: str) -> float:
        """Calculate position size based on available balance."""
        if action == 'BUY':
            balance = self.get_balance('USDT')
            # Use 10-20% of balance per trade for risk management
            max_trade = min(balance * 0.15, self.config.MAX_POSITION_SIZE)
            return max(max_trade, 0)  # Ensure non-negative
        else:  # SELL
            balance = self.get_balance('BTC')
            # Sell all BTC if we have any
            return max(balance, 0)
    
    def round_amount(self, amount: float, precision: int = 8) -> float:
        """Round amount to appropriate precision."""
        return float(Decimal(str(amount)).quantize(
            Decimal(10) ** -precision,
            rounding=ROUND_DOWN
        ))
    
    def execute_buy(self, amount: Optional[float] = None) -> Optional[Dict]:
        """Execute a buy order."""
        logger.info("=" * 50)
        logger.info("BUY SIGNAL RECEIVED")
        
        if amount is None:
            amount = self.get_position_size('BUY')
        
        # Ensure minimum trade amount (in USDT)
        if amount < 10.0:  # Minimum $10 trade
            logger.warning(f"Amount ${amount:,.2f} below minimum trade size")
            return None
        
        amount = self.round_amount(amount, precision=2)
        
        # Use paper trading
        trade = self.paper_account.buy_btc(amount)
        logger.info("=" * 50)
        return trade
    
    def execute_sell(self, amount: Optional[float] = None) -> Optional[Dict]:
        """Execute a sell order."""
        logger.info("=" * 50)
        logger.info("SELL SIGNAL RECEIVED - EXECUTING IMMEDIATELY")
        
        if amount is None:
            amount = self.get_position_size('SELL')
        
        if amount < 0.000001:  # Minimum BTC amount
            logger.warning("No BTC to sell")
            return None
        
        # Use paper trading (sell all BTC if we have any)
        trade = self.paper_account.sell_btc(amount)
        logger.info("=" * 50)
        return trade
    
    def handle_signal(self, recommendation: Dict) -> bool:
        """Handle a trading signal recommendation."""
        action = recommendation['action']
        intensity = recommendation['intensity']
        
        logger.info(f"Handling {action} signal with {intensity} intensity")
        logger.info(f"Triggered by keyword: {recommendation['keyword']}")
        logger.info(f"Signal content: {recommendation['signal'].get('content', 'N/A')[:100]}")
        
        if action == 'SELL':
            if intensity == 'IMMEDIATE':
                self.execute_sell()
                return True
            else:
                self.execute_sell()
                return True
        elif action == 'BUY':
            self.execute_buy()
            return True
        
        return False

