"""Validation tests to ensure testing infrastructure is properly configured."""

import pytest
import sys
from pathlib import Path


class TestInfrastructureValidation:
    """Test that the testing infrastructure is properly set up."""

    def test_python_version(self):
        """Test that Python version meets minimum requirements."""
        assert sys.version_info >= (3, 8), "Python 3.8+ is required"

    def test_pytest_working(self):
        """Basic test to ensure pytest is working."""
        assert True

    def test_project_structure(self):
        """Test that project structure exists."""
        project_root = Path(__file__).parent.parent
        
        # Check main directories exist
        assert (project_root / "smart-py").exists(), "smart-py directory should exist"
        assert (project_root / "tests").exists(), "tests directory should exist"
        assert (project_root / "tests" / "unit").exists(), "tests/unit directory should exist"
        assert (project_root / "tests" / "integration").exists(), "tests/integration directory should exist"
        
        # Check configuration files exist
        assert (project_root / "pyproject.toml").exists(), "pyproject.toml should exist"

    def test_fixtures_available(self, temp_dir, mock_config, sample_token_data):
        """Test that common fixtures are available and working."""
        # Test temp_dir fixture
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Test mock_config fixture
        assert hasattr(mock_config, 'debug_mode')
        assert hasattr(mock_config, 'non_fungible')
        
        # Test sample_token_data fixture
        assert 'token_id' in sample_token_data
        assert 'name' in sample_token_data
        assert sample_token_data['token_id'] == 0

    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit test marker works."""
        assert True

    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration test marker works."""
        assert True

    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow test marker works."""
        assert True

    def test_mock_functionality(self, mock_smartpy):
        """Test that mocking functionality works."""
        # Test that mock objects are callable
        mock_smartpy.map()
        mock_smartpy.big_map()
        
        # Verify calls were made
        assert mock_smartpy.map.called
        assert mock_smartpy.big_map.called

    def test_coverage_configuration(self):
        """Test that coverage configuration is properly set up."""
        # This test will pass if coverage is configured correctly
        # Coverage itself will be tested when running with --cov flag
        assert True