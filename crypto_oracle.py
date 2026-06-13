# v0.2.16
# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *

class CryptoPriceOracle(gl.Contract):
    btc_price: u256
    eth_price: u256
    bnb_price: u256

    def __init__(self):
        self.btc_price = 0
        self.eth_price = 0
        self.bnb_price = 0

    @gl.public.view
    def get_btc_price(self) -> u256:
        return self.btc_price

    @gl.public.view
    def get_eth_price(self) -> u256:
        return self.eth_price

    @gl.public.view
    def get_bnb_price(self) -> u256:
        return self.bnb_price

    @gl.public.view
    def get_all_prices(self) -> str:
        return f"BTC: ${self.btc_price} | ETH: ${self.eth_price} | BNB: ${self.bnb_price}"

    @gl.public.write
    def update_prices(self) -> None:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,binancecoin&vs_currencies=usd"

        def get_prices() -> str:
            return gl.get_webpage(url, mode="text")

        raw = gl.eq_principle_strict_eq(get_prices)
        data = gl.extract_json(raw)
        self.btc_price = int(data["bitcoin"]["usd"])
        self.eth_price = int(data["ethereum"]["usd"])
        self.bnb_price = int(data["binancecoin"]["usd"])
