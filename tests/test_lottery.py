import pytest
from script.deploy import deploy
import boa
from eth_utils import to_wei


SEND_VALUE = to_wei(1, "ether")

def test_deploy():
    lottery_contract = deploy()
    assert lottery_contract

def test_enter_raffle(lottery):
    for i in range(10):
        RANDOM_USER = boa.env.generate_address("random_user")
        boa.env.set_balance(RANDOM_USER, SEND_VALUE)
        with boa.env.prank(RANDOM_USER):
            lottery.enter_raffle(value=SEND_VALUE)
    
    assert boa.env.get_balance(lottery.address) == to_wei(10, "ether")

    entrants = []
    for i in range(10):
        entrants.append(lottery.lottery_entrants(i))
    assert len(entrants) == 10

def test_pick_winner(lottery):
    for i in range(10):
        RANDOM_USER = boa.env.generate_address("random_user")
        boa.env.set_balance(RANDOM_USER, SEND_VALUE)
        with boa.env.prank(RANDOM_USER):
            lottery.enter_raffle(value=SEND_VALUE)

    contract_balance = boa.env.get_balance(lottery.address)

    fake_random_number = 12345
    lottery.fulfillRandomWords(0, [fake_random_number])

    winner = lottery.winner()
    
    before = boa.env.get_balance(winner)
    lottery.payout_winner()
    after = boa.env.get_balance(winner)

    assert after - before == contract_balance
    assert boa.env.get_balance(lottery.address) == 0

def test_enter_raffle_reverts_without_enough_eth(lottery):
    user = boa.env.generate_address("user")
    boa.env.set_balance(user, SEND_VALUE)
    with boa.env.prank(user), pytest.raises(Exception):
        lottery.enter_raffle(value=1)
    
def test_enter_raffle_reverts_when_full(lottery):
    for i in range(100):
        u = boa.env.generate_address(f"user{i}")
        boa.env.set_balance(u, SEND_VALUE)
        with boa.env.prank(u):
            lottery.enter_raffle(value=SEND_VALUE)
    # now it’s full
    extra_user = boa.env.generate_address("extra")
    boa.env.set_balance(extra_user, SEND_VALUE)
    import pytest
    with boa.env.prank(extra_user), pytest.raises(Exception):
        lottery.enter_raffle(value=SEND_VALUE)






