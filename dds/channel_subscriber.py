"""
Mock implementation of ChannelSubscriber from unitree_sdk2py.core.channel
"""

class ChannelSubscriber:
    """
    Mock implementation of ChannelSubscriber
    """
    
    def __init__(self, topic_name, msg_type):
        """
        Initialize a mock channel subscriber
        
        Args:
            topic_name: The topic name to subscribe to
            msg_type: The message type to subscribe to
        """
        self.topic_name = topic_name
        self.msg_type = msg_type
        print(f"[Mock] ChannelSubscriber created for topic: {topic_name}")
        
    def Init(self, callback, channel_id=1):
        """
        Initialize the subscriber with a callback
        
        Args:
            callback: The callback function to call when a message is received
            channel_id: The channel ID to use (default: 1)
        
        Returns:
            True to indicate success
        """
        self.callback = callback
        print(f"[Mock] ChannelSubscriber initialized for topic: {self.topic_name} on channel: {channel_id}")
        return True
