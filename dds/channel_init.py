"""
Minimal module that provides ChannelFactoryInitialize function
"""

# Define a mock ChannelFactoryInitialize function that matches the signature
# of the original function but doesn't rely on the problematic import
def ChannelFactoryInitialize(channel_id=1):
    """
    Mock implementation of ChannelFactoryInitialize
    
    Args:
        channel_id: The channel ID to initialize (default: 1)
    
    Returns:
        True to indicate success
    """
    print(f"[Mock] ChannelFactoryInitialize called with channel_id={channel_id}")
    return True
