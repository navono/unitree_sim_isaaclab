"""
Wrapper module for unitree_sdk2py to avoid circular imports
"""

def get_channel_factory_initialize():
    """
    Import and return ChannelFactoryInitialize function from unitree_sdk2py.core.channel
    This avoids importing the entire unitree_sdk2py package
    """
    from unitree_sdk2py.core.channel import ChannelFactoryInitialize
    return ChannelFactoryInitialize
