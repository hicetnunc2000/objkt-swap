"""Shared pytest fixtures for the test suite."""

import os
import tempfile
import pytest
from unittest.mock import Mock, MagicMock
from pathlib import Path


@pytest.fixture
def temp_dir():
    """Provide a temporary directory for tests."""
    with tempfile.TemporaryDirectory() as temp_dir:
        yield Path(temp_dir)


@pytest.fixture
def temp_file(temp_dir):
    """Provide a temporary file for tests."""
    temp_file = temp_dir / "test_file.txt"
    temp_file.write_text("test content")
    return temp_file


@pytest.fixture
def mock_config():
    """Provide a mock configuration object."""
    config = Mock()
    config.debug_mode = False
    config.single_asset = False
    config.non_fungible = True
    config.readable = True
    config.force_layouts = True
    config.support_operator = True
    config.assume_consecutive_token_ids = True
    config.add_permissions_descriptor = False
    config.lazy_entry_points = False
    config.lazy_entry_points_multiple = False
    return config


@pytest.fixture
def mock_smartpy():
    """Provide a mock SmartPy context."""
    smartpy_mock = MagicMock()
    smartpy_mock.map = MagicMock()
    smartpy_mock.big_map = MagicMock()
    smartpy_mock.contract = MagicMock()
    smartpy_mock.record = MagicMock()
    smartpy_mock.variant = MagicMock()
    smartpy_mock.nat = MagicMock()
    smartpy_mock.mutez = MagicMock()
    smartpy_mock.address = MagicMock()
    return smartpy_mock


@pytest.fixture
def sample_token_data():
    """Provide sample token data for tests."""
    return {
        "token_id": 0,
        "name": "Test Token",
        "symbol": "TEST",
        "decimals": 0,
        "total_supply": 1,
        "metadata": {
            "name": "Test Token",
            "description": "A test token for unit tests",
            "image": "ipfs://test-image-hash"
        }
    }


@pytest.fixture
def sample_address():
    """Provide a sample Tezos address for tests."""
    return "tz1VSUr8wwNhLAzempoch5d6hLRiTh8Cjcjb"


@pytest.fixture
def sample_contract_address():
    """Provide a sample contract address for tests."""
    return "KT1Hkg5qeNhfwpKW4fXvq7HGZB9z2EnmCCA9"


@pytest.fixture(autouse=True)
def clean_environment():
    """Clean environment variables before and after each test."""
    # Store original environment
    original_env = dict(os.environ)
    
    yield
    
    # Restore original environment
    os.environ.clear()
    os.environ.update(original_env)


@pytest.fixture
def mock_blockchain_context():
    """Provide a mock blockchain context for testing smart contracts."""
    context = MagicMock()
    context.sender = "tz1VSUr8wwNhLAzempoch5d6hLRiTh8Cjcjb"
    context.amount = 0
    context.balance = 1000000
    context.now = 1640995200  # 2022-01-01 00:00:00 UTC
    context.level = 100000
    context.chain_id = "NetXdQprcVkpaWU"
    return context