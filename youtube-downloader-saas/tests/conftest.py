# Workaround for this environment: Some httpx.Client versions don't accept an 'app' kw;
# Starlette TestClient passes 'app' and expects it to work. Patch httpx.Client.__init__
# to quietly accept and discard 'app' when used by TestClient.
import httpx

_orig_init = httpx.Client.__init__

def _patched_init(self, *args, **kwargs):
    # Remove 'app' if present to maintain compatibility
    kwargs.pop("app", None)
    return _orig_init(self, *args, **kwargs)

httpx.Client.__init__ = _patched_init
