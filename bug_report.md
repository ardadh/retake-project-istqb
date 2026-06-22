# Bug report prepared for GitHub Issue

## Title
`Emoji()` silently accepts an invalid variant value instead of raising an error

## Steps to reproduce
1. Install Rich 15.0.0.
2. Run the following code:
   ```python
   from rich.emoji import Emoji
   print(str(Emoji("smiley", variant="wrong")))
   ```

## Expected result
The constructor should reject the invalid variant value and raise a clear exception, for example `ValueError("invalid emoji variant")`.

## Actual result
The object is created successfully and the variant is ignored, because `self.VARIANTS.get(variant, "")` returns an empty string.

## Severity
Minor / Medium. It does not usually crash the program, but it hides invalid input and may make tests pass even when callers send the wrong value.

## Environment
- Python 3.13.5
- Rich 15.0.0
- OS: Linux / GitHub Actions Ubuntu latest
