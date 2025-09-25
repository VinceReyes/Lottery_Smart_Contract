# pragma version 0.4.3
# @license MIT

# Minimal mock Chainlink ETH/USD feed
@external
@view
def latestRoundData() -> (uint80, int256, uint256, uint256, uint80):
    # Returning ETH/USD = $2000 with 8 decimals
    return (0, 2000 * 10**8, 0, 0, 0)

