"""
Direct import of ChannelFactoryInitialize to avoid circular imports
This module directly imports the C extension module that provides ChannelFactoryInitialize
without going through the unitree_sdk2py package's __init__.py
"""

import sys
import importlib.util
import os
from pathlib import Path

def get_channel_factory_initialize():
    """
    Directly import the core.channel module from unitree_sdk2py
    without going through the package's __init__.py
    """
    try:
        # Find the site-packages directory
        site_packages = None
        for path in sys.path:
            if path.endswith('site-packages'):
                site_packages = path
                break
        
        if not site_packages:
            raise ImportError("Could not find site-packages directory")
        
        # Path to the core/channel.py module
        channel_path = os.path.join(site_packages, 'unitree_sdk2py', 'core', 'channel.py')
        
        if not os.path.exists(channel_path):
            raise ImportError(f"Could not find {channel_path}")
        
        # Load the module directly
        spec = importlib.util.spec_from_file_location("unitree_channel", channel_path)
        unitree_channel = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(unitree_channel)
        
        # Return the ChannelFactoryInitialize function
        return unitree_channel.ChannelFactoryInitialize
    except Exception as e:
        print(f"Error importing ChannelFactoryInitialize: {e}")
        # Fallback to direct import as a last resort
        try:
            from unitree_sdk2py.core.channel import ChannelFactoryInitialize
            return ChannelFactoryInitialize
        except Exception as e2:
            print(f"Fallback import also failed: {e2}")
            raise ImportError("Could not import ChannelFactoryInitialize") from e2
