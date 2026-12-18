"""Tests for validate_path function"""
import pytest
from src.file_size_calculator import validate_path


class TestValidatePathValidInputs:
    """Test cases for valid paths"""
    
    def test_valid_absolute_path(self):
        """should return True for a valid absolute path"""
        result = validate_path('/home/user/documents')
        assert result is True
    
    def test_valid_relative_path(self):
        """should return True for a valid relative path"""
        result = validate_path('./my-folder/file.txt')
        assert result is True
    
    def test_simple_filename(self):
        """should return True for a simple filename"""
        result = validate_path('document.pdf')
        assert result is True


class TestValidatePathInvalidInputs:
    """Test cases for invalid inputs"""
    
    def test_empty_string(self):
        """should raise ValueError for empty string path"""
        with pytest.raises(ValueError) as exc_info:
            validate_path('')
        assert 'empty' in str(exc_info.value).lower()
    
    def test_whitespace_only(self):
        """should raise ValueError for whitespace-only path"""
        with pytest.raises(ValueError) as exc_info:
            validate_path('   ')
        assert 'whitespace' in str(exc_info.value).lower()
    
    def test_none_input(self):
        """should raise TypeError for None"""
        with pytest.raises(TypeError):
            validate_path(None)
    
    def test_integer_input(self):
        """should raise TypeError for integer input"""
        with pytest.raises(TypeError):
            validate_path(123)
    
    def test_list_input(self):
        """should raise TypeError for list input"""
        with pytest.raises(TypeError):
            validate_path(['folder', 'file'])


class TestValidatePathEdgeCases:
    """Test cases for edge cases"""
    
    def test_single_space(self):
        """should raise ValueError for single space"""
        with pytest.raises(ValueError):
            validate_path(' ')
    
    def test_tabs_only(self):
        """should raise ValueError for tabs only"""
        with pytest.raises(ValueError):
            validate_path('\t\t')
