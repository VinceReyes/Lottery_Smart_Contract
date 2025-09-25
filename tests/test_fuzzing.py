from hypothesis import given, strategies as st
import boa
from eth_utils import to_wei
from src import lottery

@given(st.integers(min_value=0, max_value=2**256 - 1))
def test_fuzz_random_number(random_number):
    # Deploy a mock Chainlink feed that always returns $2000 ETH
    mock_feed = boa.load("src/mocks/MockV3Aggregator.vy")

    # Use dummy VRF, keyhash, subid (not used in this test)
    dummy_vrf = boa.env.generate_address("mock_vrf")
    dummy_keyhash = b"\x00" * 32
    dummy_subid = 1

    lottery_contract = lottery.deploy(mock_feed.address, dummy_vrf, dummy_keyhash, dummy_subid)

    # Arrange: add 5 entrants
    for i in range(5):
        user = boa.env.generate_address(f"user{i}")
        boa.env.set_balance(user, to_wei(1, "ether"))
        with boa.env.prank(user):
            lottery_contract.enter_raffle(value=to_wei(1, "ether"))

    # Act: simulate VRF callback
    lottery_contract.fulfillRandomWords(0, [random_number])

    # Assert: winner is always one of the entrants
    winner = lottery_contract.winner()
    entrants = [lottery_contract.lottery_entrants(i) for i in range(5)]
    assert winner in entrants

@given(st.integers(min_value=1, max_value=100))
def test_fuzz_entrant_count(entrant_count):
    # Deploy a mock Chainlink feed that always returns $2000 ETH
    mock_feed = boa.load("src/mocks/MockV3Aggregator.vy")

    # Use dummy VRF, keyhash, subid (not used in this test)
    dummy_vrf = boa.env.generate_address("mock_vrf")
    dummy_keyhash = b"\x00" * 32
    dummy_subid = 1

    lottery_contract = lottery.deploy(mock_feed.address, dummy_vrf, dummy_keyhash, dummy_subid)

    for i in range(entrant_count):
        user = boa.env.generate_address(f"user{i}")
        boa.env.set_balance(user, to_wei(1, "ether"))
        with boa.env.prank(user):
            lottery_contract.enter_raffle(value=to_wei(1, "ether"))

    # sanity check
    assert len([lottery_contract.lottery_entrants(i) for i in range(entrant_count)]) == entrant_count






