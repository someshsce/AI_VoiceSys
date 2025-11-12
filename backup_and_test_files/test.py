#from TTS.api import TTS

# List all available models
#available_models = TTS.list_models()

# Print the available models
#print(available_models)

from TTS.utils.manage import ModelManager

# Create a ModelManager object
model_manager = ModelManager()

# List all available models
available_models = model_manager.list_models()

# Print the available models
print(available_models)

