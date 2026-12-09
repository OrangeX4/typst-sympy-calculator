# Changelog

## 0.7.0

- Regenerate the Typst grammar with ANTLR 4.13.2, matching the Python runtime.
- Support modern Python, including Python 3.13 and 3.14. Python 3.9 or newer is required.
- Support Typst's `dot` multiplication operator and `exp` function.
- Format symbolic Piecewise results as Typst `cases` expressions.
- Isolate registered functions and operators between calculator instances.
- Add automated tests across supported Python versions.

Existing calculator imports and method names remain unchanged. The accompanying
VS Code extension 0.6.0 requires a configured Python environment; run
`python -m pip install --upgrade typst-sympy-calculator Flask` in that environment
after 0.7.0 is published, then reload VS Code.
