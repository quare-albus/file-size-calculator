"""
File Size Calculator Utility
Converts bytes to human-readable file sizes (B, KB, MB, GB)
"""

def format_size(bytes_value):
    """Convert bytes to human-readable size string"""
    if not isinstance(bytes_value, (int, float)):
        raise ValueError('Invalid size: must be a number')
    
    # Check for infinity or NaN using the math module
    import math
    if not math.isfinite(bytes_value):
        raise ValueError('Invalid size: must be a finite number')
    
    units = [' B', ' KB', ' MB', ' GB', ' TB']
    kilo = 1024
    
    index = 0
    while bytes_value >= kilo and index < len(units) - 1:
        bytes_value /= kilo
        index += 1
    
    return f"{bytes_value:.2f}{units[index]}"

def validate_path(path):
    """Validate that path is a non-empty string"""
    if not isinstance(path, str):
        raise TypeError('Path must be a string')
    
    if not path.strip():
        raise ValueError('Path cannot be empty or whitespace only')
    
    return True


if __name__ == "__main__":
    # Example usage
    print(f"0 bytes: {format_size(0)}")
    print(f"1 byte: {format_size(1)}")
    print(f"1024 bytes: {format_size(1024)}")
    
    validate_path('/home/user')  # Should work
    validate_path('')            # Will raise error
