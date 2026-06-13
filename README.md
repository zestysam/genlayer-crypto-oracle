# CryptoPriceOracle — GenLayer Intelligent Contract

A decentralized crypto price oracle built on GenLayer's AI-powered blockchain.
Fetches live BTC, ETH and BNB prices from CoinGecko using GenLayer's unique
non-deterministic execution and stores them on-chain through validator consensus.

## What Makes This Special

Unlike traditional smart contracts that only use on-chain data, GenLayer
Intelligent Contracts can access the real world. This oracle uses gl.get_webpage
to fetch live prices and gl.eq_principle_strict_eq to ensure all validators
agree on the result before storing it on-chain — no centralized price feed needed.

## Contract Details

- Network: GenLayer Bradbury Testnet
- Contract Address: 0x12...5b5E
- Language: Python (GenVM)

## Methods

### Read (free)
- get_btc_price() — returns BTC price in USD
- get_eth_price() — returns ETH price in USD
- get_bnb_price() — returns BNB price in USD
- get_all_prices() — returns all three prices in one string

### Write
- update_prices() — fetches latest prices from CoinGecko via AI consensus

## How It Works

1. Anyone calls update_prices()
2. GenLayer validators each independently fetch the CoinGecko API
3. eq_principle_strict_eq ensures all validators return the same price
4. Consensus is reached and prices are stored on-chain
5. Anyone can read the prices for free

## Built By

- Builder: Zestysam
- Platform: GenLayer Studio + Pydroid 3 (Android)
- Testnet: Bradbury
