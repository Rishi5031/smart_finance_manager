import asyncio
import json
import urllib.request
import urllib.error

class ApiService:
    """Service handling asynchronous calls to external APIs."""

    def _fetch_json(self, url):
        """Synchronous fetch wrapped later in to_thread."""
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=5) as response:
                return json.loads(response.read().decode('utf-8'))
        except urllib.error.URLError as e:
            raise Exception(f"API Error fetching {url}: {e}")
        except json.JSONDecodeError:
            raise Exception(f"Invalid JSON received from {url}")

    async def get_exchange_rate(self):
        """Phase 10: Fetch Currency Exchange Rates (USD/EUR -> INR)."""
        url = "https://api.exchangerate-api.com/v4/latest/USD"
        try:
            data = await asyncio.to_thread(self._fetch_json, url)
            inr_rate = data.get("rates", {}).get("INR", "N/A")
            return f"1 USD = {inr_rate} INR"
        except Exception as e:
            return f"Currency Error: {e}"

    async def get_crypto_prices(self):
        """Phase 10: Fetch Bitcoin and Ethereum Prices."""
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
        try:
            data = await asyncio.to_thread(self._fetch_json, url)
            btc = data.get("bitcoin", {}).get("usd", "N/A")
            eth = data.get("ethereum", {}).get("usd", "N/A")
            return f"Bitcoin: ${btc} | Ethereum: ${eth}"
        except Exception as e:
            # Fallback to binance if coingecko is rate limited
            url_btc = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
            try:
                data_btc = await asyncio.to_thread(self._fetch_json, url_btc)
                btc = data_btc.get("price", "N/A")
                return f"Bitcoin: ${btc} | Ethereum: N/A"
            except Exception:
                return f"Crypto Error: {e}"

    async def get_gold_price(self):
        """Phase 10: Fetch Gold Price (Proxy via PAXG on Binance)."""
        url = "https://api.binance.com/api/v3/ticker/price?symbol=PAXGUSDT"
        try:
            data = await asyncio.to_thread(self._fetch_json, url)
            price = data.get("price", "N/A")
            return f"Gold (PAXG): ${price} per oz"
        except Exception as e:
            return f"Gold Error: {e}"

    async def fetch_dashboard_data(self):
        """Phase 11: Async Financial Dashboard using asyncio.gather()."""
        print("Fetching real-time financial data concurrently...")
        
        # Run all three fetch tasks concurrently
        results = await asyncio.gather(
            self.get_exchange_rate(),
            self.get_crypto_prices(),
            self.get_gold_price(),
            return_exceptions=True
        )
        
        # Display the gathered results
        print("\n--- Live Financial Dashboard ---")
        print(f"Currency: {results[0] if not isinstance(results[0], Exception) else 'Error'}")
        print(f"Crypto  : {results[1] if not isinstance(results[1], Exception) else 'Error'}")
        print(f"Gold    : {results[2] if not isinstance(results[2], Exception) else 'Error'}")
        print("--------------------------------")
