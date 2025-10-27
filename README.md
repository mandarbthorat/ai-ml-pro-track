py -3.12 -m venv .venv

..venvScriptsactivate

python -m pip install --upgrade pip

pip install black flake8 isort mypy pytest pre-commit pandas numpy nbstripout

pip freeze  pythonrequirements-dev.txt



