# Installation and runtime prerequisites

## Offline pattern

The bundled Wayback timestamp fixture is converted to ISO capture time using Python's standard library. It does not require waybackpy, a URL, network access, or an Internet Archive account:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional waybackpy package

The README lists waybackpy in historical fleet Python tooling but does not pin a version. Follow the upstream [waybackpy project](https://github.com/akamhy/waybackpy), select an exact release, verify supported Python versions, and install it in a dedicated virtual environment. Record the package version and resolved dependencies before claiming reproducibility.

Live availability queries and save/archive requests contact the Internet Archive. Respect its usage policies, rate limits, and request constraints. Archive only URLs you are authorized to submit; do not imply that an archive request guarantees capture or that a timestamp proves the content's authenticity.

**Status: offline timestamp fixture runnable; package pin and live Internet Archive API behavior remain unverified.**
