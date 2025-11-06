"""
Paper Trading Engine - Simulates trading with virtual money.
"""
import json
import os
from datetime import datetime
from typing import Dict, List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class PaperTradingAccount:
    """Manages a simulated trading account with virtual balance."""
    
    def __init__(self, initial_balance: float = 1_000_000.0, trading_pair: str = "BTC/USDT"):
        self.initial_balance = initial_balance
        self.usdt_balance = initial_balance
        self.btc_balance = 0.0
        self.trading_pair = trading_pair
        self.trade_history: List[Dict] = []
        self.positions: List[Dict] = []
        self.data_file = 'paper_trading_data.json'
        self._load_state()
        logger.info(f"Paper Trading Account initialized with ${self.usdt_balance:,.2f}")
    
    def _load_state(self):
        """Load previous state from file if it exists."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.usdt_balance = data.get('usdt_balance', self.initial_balance)
                    self.btc_balance = data.get('btc_balance', 0.0)
                    self.trade_history = data.get('trade_history', [])
                    self.positions = data.get('positions', [])
                logger.info(f"Loaded previous state: ${self.usdt_balance:,.2f} USDT, {self.btc_balance:.8f} BTC")
            except Exception as e:
                logger.error(f"Error loading state: {e}")
                self._reset()
        else:
            self._reset()
    
    def _save_state(self):
        """Save current state to file."""
        try:
            data = {
                'usdt_balance': self.usdt_balance,
                'btc_balance': self.btc_balance,
                'trade_history': self.trade_history,
                'positions': self.positions,
                'last_updated': datetime.now().isoformat()
            }
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving state: {e}")
    
    def _reset(self):
        """Reset account to initial state."""
        self.usdt_balance = self.initial_balance
        self.btc_balance = 0.0
        self.trade_history = []
        self.positions = []
    
    def _get_current_price(self) -> float:
        """Simulate current BTC price (you could fetch from an API)."""
        # In a real implementation, fetch from exchange API
        return 45000.0  # Approximate BTC price
    
    def buy_btc(self, usdt_amount: float) -> Optional[Dict]:
        """Buy BTC with USDT."""
        if usdt_amount > self.usdt_balance:
            logger.error(f"Insufficient balance. Have ${self.usdt_balance:,.2f}, need ${usdt_amount:,.2f}")
            return None
        
        current_price = self._get_current_price()
        btc_amount = usdt_amount / current_price
        
        self.usdt_balance -= usdt_amount
        self.btc_balance += btc_amount
        
        trade = {
            'type': 'BUY',
            'timestamp': datetime.now().isoformat(),
            'usdt_amount': usdt_amount,
            'btc_amount': btc_amount,
            'price': current_price,
            'new_usdt_balance': self.usdt_balance,
            'new_btc_balance': self.btc_balance
        }
        
        self.trade_history.append(trade)
        self._save_state()
        
        logger.info(f"✓ BOUGHT {btc_amount:.8f} BTC for ${usdt_amount:,.2f} at ${current_price:,.2f}")
        logger.info(f"  Balance: ${self.usdt_balance:,.2f} USDT | {self.btc_balance:.8f} BTC")
        
        return trade
    
    def sell_btc(self, btc_amount: float) -> Optional[Dict]:
        """Sell BTC for USDT."""
        if btc_amount > self.btc_balance:
            logger.error(f"Insufficient BTC. Have {self.btc_balance:.8f}, need {btc_amount:.8f}")
            # Sell all available BTC
            btc_amount = self.btc_balance
        
        if btc_amount <= 0:
            logger.warning("No BTC to sell")
            return None
        
        current_price = self._get_current_price()
        usdt_amount = btc_amount * current_price
        
        self.usdt_balance += usdt_amount
        self.btc_balance -= btc_amount
        
        trade = {
            'type': 'SELL',
            'timestamp': datetime.now().isoformat(),
            'usdt_amount': usdt_amount,
            'btc_amount': btc_amount,
            'price': current_price,
            'new_usdt_balance': self.usdt_balance,
            'new_btc_balance': self.btc_balance
        }
        
        self.trade_history.append(trade)
        self._save_state()
        
        logger.info(f"✓ SOLD {btc_amount:.8f} BTC for ${usdt_amount:,.2f} at ${current_price:,.2f}")
        logger.info(f"  Balance: ${self.usdt_balance:,.2f} USDT | {self.btc_balance:.8f} BTC")
        
        return trade
    
    def get_total_value(self) -> Dict:
        """Calculate total portfolio value."""
        current_price = self._get_current_price()
        total_value = self.usdt_balance + (self.btc_balance * current_price)
        pnl = total_value - self.initial_balance
        pnl_percent = (pnl / self.initial_balance) * 100
        
        return {
            'total_value': total_value,
            'pnl': pnl,
            'pnl_percent': pnl_percent,
            'current_price': current_price
        }
    
    def print_status(self):
        """Print current account status."""
        stats = self.get_total_value()
        
        print("\n" + "=" * 70)
        print("PAPER TRADING ACCOUNT STATUS")
        print("=" * 70)
        print(f"USDT Balance:     ${self.usdt_balance:,.2f}")
        print(f"BTC Balance:      {self.btc_balance:.8f} BTC")
        print(f"BTC Value:         ${self.btc_balance * stats['current_price']:,.2f}")
        print(f"Total Value:       ${stats['total_value']:,.2f}")
        print(f"Initial Balance:   ${self.initial_balance:,.2f}")
        print(f"P/L:               ${stats['pnl']:,.2f} ({stats['pnl_percent']:+.2f}%)")
        print(f"Total Trades:      {len(self.trade_history)}")
        print("=" * 70 + "\n")
    
    def get_recent_trades(self, limit: int = 10) -> List[Dict]:
        """Get recent trades."""
        return self.trade_history[-limit:] if self.trade_history else []
    
    def reset_account(self):
        """Reset account to initial balance."""
        logger.warning("Resetting paper trading account...")
        self._reset()
        self._save_state()
        if os.path.exists(self.data_file):
            os.remove(self.data_file)
        logger.info("Account reset complete")

