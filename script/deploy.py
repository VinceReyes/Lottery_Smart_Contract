from src import lottery
from moccasin.boa_tools import VyperContract

FEED = "0x694AA1769357215DE4FAC081bf1f309aDC325306"
COORDINATOR = "0x8103B0A8A00be2DDC778e6e7eaa21791Cd364625"
KEYHASH = bytes.fromhex("474e34a077df58807dbe9c96d3c009b23b3c6d0cce433e59bbf5b34f823bc56c")
SUBID = 3419

def deploy() -> VyperContract:
    lottery_contract: VyperContract = lottery.deploy(FEED, COORDINATOR, KEYHASH, SUBID)
    print(f"Contract Deployed at {lottery_contract}")
    return lottery_contract

def moccasin_main() -> VyperContract:
    return deploy()
