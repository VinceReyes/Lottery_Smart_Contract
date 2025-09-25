import pytest
import boa

@pytest.fixture
def mock_feed():
    return boa.load("src/mocks/MockV3Aggregator.vy")

@pytest.fixture
def lottery(mock_feed):
    dummy_coordinator = boa.env.generate_address("vrf_coordinator")
    dummy_keyhash = b"\x00" * 32
    dummy_subid = 1
    return boa.load(
        "src/lottery.vy",
        mock_feed.address,
        dummy_coordinator,
        dummy_keyhash,
        dummy_subid
    )
