# Python and Project Setup Notes

A Python virtual environment keeps project dependencies isolated. Without a virtual environment, packages installed for one project can accidentally break another project.

The usual setup flow is:
1. Create a virtual environment with python -m venv .venv.
2. Activate the virtual environment.
3. Upgrade pip.
4. Install dependencies from requirements.txt.
5. Store secrets such as API keys in a .env file.

The .env file should not be committed to Git. It contains local secrets such as OPENROUTER_API_KEY.

requirements.txt is a simple list of Python packages needed by the project. Running pip install -r requirements.txt installs all required dependencies in one command.

Jupyter notebooks are useful for AI learning because students can run one cell at a time, inspect intermediate values, and experiment with different prompts, chunk sizes, and questions.
