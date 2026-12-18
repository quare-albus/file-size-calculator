"""Tests for format_size function"""
import pytest
from src.file_size_calculator import format_size


class TestFormatSize:
    """Test cases for format_size function"""
    
    def test_zero_bytes(self):
        """should format 0 bytes as '0.00 B'"""
        result = format_size(0)
        assert result == "0.00 B"
    
    def test_one_byte(self):
        """should format 1 byte as '1.00 B'"""
        result = format_size(1)
        assert result == "1.00 B"
    
    def test_999_bytes(self):
        """should format 999 bytes as '999.00 B'"""
        result = format_size(999)
        assert result == "999.00 B"
    
    def test_1024_bytes(self):
        """should format 1024 bytes as '1.0 KB'"""
        result = format_size(1024)
        assert result == "1.00 KB"
    
    def test_1536_bytes(self):
        """should format 1536 bytes as '1.5 KB'"""
        result = format_size(1536)
        assert result == "1.50 KB"
    
    def test_2097152_bytes(self):
        """should format 2097152 bytes as '2.0 MB'"""
        result = format_size(2097152)
        assert result == "2.00 MB"


class TestInvalidInputs:
    """Test cases for invalid inputs"""
    
    def test_negative_value(self):
        """should handle negative values"""
        result = format_size(-100)
        assert result.startswith("-")
    
    def test_float_value(self):
        """should handle float values"""
        result = format_size(1536.5)
        assert "KB" in result
    
    def test_very_large_number(self):
        """should handle very large numbers"""
        result = format_size(1099511627776)  # 1 TB
        assert "TB" in result


class TestInvalidTypes:
    """Test cases for invalid types"""
    
    def test_none_input(self):
        """should raise ValueError for None"""
        with pytest.raises(ValueError):
            format_size(None)
    
    def test_string_input(self):
        """should raise ValueError for string input"""
        with pytest.raises(ValueError):
            format_size("100")
    
    def test_infinity(self):
        """should raise ValueError for infinity"""
        with pytest.raises(ValueError):
            import math
            format_size(float('inf'))
    
    def test_nan(self):
        """should raise ValueError for NaN"""
        with pytest.raises(ValueError):
            import math
            format_size(float('nan'))
