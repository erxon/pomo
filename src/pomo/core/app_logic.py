class AppLogic:
    def __init__(self, config):
        self.config = config
        self.data = []
    
    def process_data(self, input_data):
        """Business logic separated from GUI"""
        # Process data here
        processed = self._validate_and_process(input_data)
        return processed
    
    def _validate_and_process(self, data):
        # Validation and processing logic
        return data.upper()