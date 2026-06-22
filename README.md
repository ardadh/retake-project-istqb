# ISTQB CTFL v4.0 Retake Project - Rich Emoji Component

This repository contains the tests and CI configuration for an individual retake assignment.

Selected project: Rich
Selected module/component: `rich.emoji.Emoji`

## Run locally

```bash
pip install -r requirements.txt
pytest --cov=rich.emoji --cov-branch --cov-report=term-missing
python -m flake8 $(python -c "import rich.emoji; print(rich.emoji.__file__)") --statistics --count
python -m pylint $(python -c "import rich.emoji; print(rich.emoji.__file__)") -rn --score=y
```
