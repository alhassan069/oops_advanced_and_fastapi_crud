from abc import ABC, abstractmethod



class MediaContent(ABC):
    """
    Abstract Base Classes:
    MediaContent(ABC): Base class for all media types
    Abstract methods: play(), get_duration(), get_file_size(), calculate_streaming_cost()
    Concrete methods: add_rating(), get_average_rating(), is_premium_content()
    """
    pass

class StreamingDevice(ABC):
    """
    StreamingDevice(ABC): Base class for different devices
    Abstract methods: connect(), stream_content(), adjust_quality()
    Concrete methods: get_device_info(), check_compatibility()
    """
    pass


