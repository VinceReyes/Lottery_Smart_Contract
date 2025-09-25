# pragma version 0.4.3
# @license MIT

interface AggregatorV3Interface:
    def latestRoundData() -> (uint80, int256, uint256, uint256, uint80): view

interface VRFCoordinatorV2Interface:
    def requestRandomWords(
        keyHash: bytes32,
        subId: uint64,
        minimumRequestConfirmations: uint16,
        callbackGasLimit: uint32,
        numWords: uint32
    ) -> uint256: nonpayable

lottery_entrants: public(DynArray[address, 100])
vrf_coordinator: public(address)
keyHash: public(bytes32)
subId: public(uint64)
requestId: public(uint256)
random_result: public(uint256)
winner: public(address)
price_feed: public(address)

WEI_PER_ETH: constant(uint256) = 10**18
USD_SCALE: constant(uint256) = 10**8
MINIMUM_USD: constant(uint256) = 5 * USD_SCALE

@deploy
def __init__(feed: address, coordinator: address, keyHash: bytes32, subId: uint64):
    self.price_feed = feed
    self.lottery_entrants = empty(DynArray[address, 100])

    self.vrf_coordinator = coordinator
    self.keyHash = keyHash
    self.subId = subId

@external
@payable
def enter_raffle():
    result: (uint80, int256, uint256, uint256, uint80) = staticcall AggregatorV3Interface(self.price_feed).latestRoundData()
    answer: int256 = result[1]
    price_eth_usd: uint256 = convert(answer, uint256)

    required_eth: uint256 = (MINIMUM_USD * WEI_PER_ETH) // price_eth_usd

    assert msg.value >= required_eth, "$5 Minimum"
    assert len(self.lottery_entrants) < 100, "Lottery full"

    self.lottery_entrants.append(msg.sender)


@external
def pick_winner_request():
    self.requestId = extcall VRFCoordinatorV2Interface(self.vrf_coordinator).requestRandomWords(
        self.keyHash,
        self.subId,
        3,
        200000,
        1
    )

@external
def fulfillRandomWords(requestId: uint256, randomWords: DynArray[uint256, 10]):
    self.random_result = randomWords[0]

    entrant_count: uint256 = len(self.lottery_entrants)
    assert entrant_count > 1, "Need 2 or more entrants"
    index: uint256 = self.random_result % entrant_count
    self.winner = self.lottery_entrants[index]

@external
def payout_winner():
    assert self.winner != empty(address), "No winner yet"
    amount: uint256 = self.balance
    assert amount > 0, "No funds to payout"

    send(self.winner, amount)

    self.winner = empty(address)
    self.lottery_entrants = empty(DynArray[address, 100])
    

    

    
    

    
    



    
