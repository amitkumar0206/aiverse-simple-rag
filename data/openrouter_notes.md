# OpenRouter Notes for This Lab

OpenRouter provides an OpenAI-compatible chat completions API. In this project, the OpenAI Python SDK is configured with the OpenRouter base URL.

The project expects an environment variable named OPENROUTER_API_KEY. Students should create their own key and paste it into a local .env file.

The default model in this project is set in OPENROUTER_MODEL. Students can change the model as long as the selected model supports chat completions in OpenRouter.

The project uses local sentence-transformer embeddings for retrieval. This means OpenRouter is used only for final answer generation, not for generating embeddings. This helps keep the lab simple and reduces API calls.
