#!/usr/bin/env python3
"""Runner di test di riserva, solo standard library.

Serve quando pytest non è installabile (es. macchina ponte senza accesso a PyPI).
Supporta il sottoinsieme di pytest usato nei lab: funzioni e classi ``test_*``,
fixture semplici (anche da ``src/python/tests/conftest.py`` e con ``yield``),
``pytest.mark.parametrize``, ``pytest.mark.skip``/``skipif``, ``pytest.raises``,
``pytest.approx``, ``pytest.skip`` e ``pytest.fail``.

Non sostituisce pytest: appena possibile usate ``pip install -r src/python/requirements-dev.txt``.

Uso:
    python scripts/mini_pytest.py [-q] [-k TESTO] [percorsi...]   (default: src/python/tests/)
"""

from __future__ import annotations

import importlib.util
import inspect
import itertools
import math
import re
import sys
import traceback
import types
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT / "src" / "python"


class SkipTest(Exception):
    """Test saltato."""


class UnsupportedFixture(Exception):
    """Fixture non supportata dal runner di riserva."""


# --------------------------------------------------------------------------- shim pytest


class _ExcInfo:
    def __init__(self) -> None:
        self.type: type[BaseException] | None = None
        self.value: BaseException | None = None


class _RaisesContext:
    def __init__(self, expected: Any, match: str | None) -> None:
        self.expected = expected
        self.match = match
        self.excinfo = _ExcInfo()

    def __enter__(self) -> _ExcInfo:
        return self.excinfo

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> bool:
        if exc_type is None:
            raise AssertionError(f"DID NOT RAISE {self.expected!r}")
        if not issubclass(exc_type, self.expected):
            return False
        if self.match is not None and not re.search(self.match, str(exc)):
            raise AssertionError(f"Il messaggio {str(exc)!r} non corrisponde a {self.match!r}")
        self.excinfo.type = exc_type
        self.excinfo.value = exc
        return True


def _raises(expected: Any, *args: Any, match: str | None = None, **kwargs: Any) -> Any:
    ctx = _RaisesContext(expected, match)
    if args:
        func, rest = args[0], args[1:]
        with ctx:
            func(*rest, **kwargs)
        return ctx.excinfo
    return ctx


class _Approx:
    def __init__(self, expected: Any, rel: float | None = None, abs: float | None = None) -> None:
        self.expected = expected
        self.rel = 1e-6 if rel is None else rel
        self.abs = 1e-12 if abs is None else abs

    def __eq__(self, other: object) -> bool:
        try:
            return math.isclose(float(other), float(self.expected), rel_tol=self.rel, abs_tol=self.abs)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            return False

    def __ne__(self, other: object) -> bool:
        return not self.__eq__(other)

    def __repr__(self) -> str:
        return f"approx({self.expected!r})"


def _fixture(func: Callable[..., Any] | None = None, **_kwargs: Any) -> Any:
    def deco(f: Callable[..., Any]) -> Callable[..., Any]:
        f._mini_fixture = True  # type: ignore[attr-defined]
        return f

    return deco(func) if callable(func) else deco


class _Marker:
    """Marker generico (es. @pytest.mark.slow): non fa nulla."""

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        if len(args) == 1 and callable(args[0]) and not kwargs:
            return args[0]
        return lambda f: f


class _Mark:
    def parametrize(self, argnames: Any, argvalues: Any, ids: Any = None, **_kw: Any) -> Any:
        names = [n.strip() for n in argnames.split(",")] if isinstance(argnames, str) else list(argnames)

        def deco(f: Callable[..., Any]) -> Callable[..., Any]:
            f.__dict__.setdefault("_mini_params", []).insert(0, (names, list(argvalues), ids))
            return f

        return deco

    def skip(self, *args: Any, reason: str = "", **_kw: Any) -> Any:
        def deco(f: Callable[..., Any]) -> Callable[..., Any]:
            f._mini_skip = reason or "skip"  # type: ignore[attr-defined]
            return f

        if len(args) == 1 and callable(args[0]):
            return deco(args[0])
        return deco

    def skipif(self, condition: Any, *_args: Any, reason: str = "", **_kw: Any) -> Any:
        def deco(f: Callable[..., Any]) -> Callable[..., Any]:
            if condition:
                f._mini_skip = reason or "skipif"  # type: ignore[attr-defined]
            return f

        return deco

    def __getattr__(self, _name: str) -> _Marker:
        return _Marker()


def _skip(reason: str = "") -> None:
    raise SkipTest(reason)


def _fail(reason: str = "") -> None:
    raise AssertionError(reason)


def install_shim() -> None:
    shim = types.ModuleType("pytest")
    shim.__dict__.update(
        fixture=_fixture,
        mark=_Mark(),
        raises=_raises,
        approx=_approx_factory,
        skip=_skip,
        fail=_fail,
        __mini__=True,
    )
    sys.modules["pytest"] = shim


def _approx_factory(expected: Any, rel: float | None = None, abs: float | None = None) -> _Approx:
    return _Approx(expected, rel=rel, abs=abs)


# --------------------------------------------------------------------------- raccolta


def _load_module(path: Path) -> types.ModuleType:
    try:
        parts = path.resolve().relative_to(PROJECT).with_suffix("").parts
    except ValueError:
        parts = path.with_suffix("").parts[-2:]
    name = "mini_" + "_".join(parts)
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Impossibile caricare {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _fixtures_of(module: types.ModuleType) -> dict[str, Callable[..., Any]]:
    return {n: o for n, o in vars(module).items() if callable(o) and getattr(o, "_mini_fixture", False)}


def _expand(func: Callable[..., Any]) -> list[tuple[str, dict[str, Any]]]:
    params = getattr(func, "_mini_params", [])
    if not params:
        return [("", {})]
    groups = []
    for names, values, ids in params:
        group = []
        for i, value in enumerate(values):
            vals = value if len(names) > 1 else (value,)
            label = ids[i] if isinstance(ids, (list, tuple)) and i < len(ids) else "-".join(str(v) for v in vals)
            group.append((str(label), dict(zip(names, vals))))
        groups.append(group)
    result = []
    for combo in itertools.product(*groups):
        label = "-".join(c[0] for c in combo)
        merged: dict[str, Any] = {}
        for _, kw in combo:
            merged.update(kw)
        result.append((f"[{label}]", merged))
    return result


def _collect_files(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for p in paths or [str(PROJECT / "tests")]:
        path = (Path.cwd() / p).resolve() if not Path(p).is_absolute() else Path(p)
        if not path.exists() and (PROJECT / p).exists():
            path = (PROJECT / p).resolve()
        if path.is_dir():
            files.extend(sorted(path.rglob("test_*.py")))
        elif path.is_file():
            files.append(path)
        else:
            print(f"Percorso non trovato: {p}", file=sys.stderr)
    return files


# --------------------------------------------------------------------------- esecuzione


def _resolve(name: str, fixtures: dict[str, Callable[..., Any]], cache: dict[str, Any], teardowns: list[Any]) -> Any:
    if name in cache:
        return cache[name]
    if name not in fixtures:
        raise UnsupportedFixture(name)
    func = fixtures[name]
    kwargs = {p: _resolve(p, fixtures, cache, teardowns) for p in inspect.signature(func).parameters}
    value = func(**kwargs)
    if inspect.isgenerator(value):
        gen = value
        value = next(gen)
        teardowns.append(gen)
    cache[name] = value
    return value


def _run_one(func: Callable[..., Any], params: dict[str, Any], fixtures: dict[str, Callable[..., Any]], skip_self: bool) -> None:
    if getattr(func, "_mini_skip", None):
        raise SkipTest(func._mini_skip)  # type: ignore[attr-defined]
    cache: dict[str, Any] = dict(params)
    teardowns: list[Any] = []
    try:
        names = list(inspect.signature(func).parameters)
        if skip_self:
            names = names[1:]
        kwargs = {n: _resolve(n, fixtures, cache, teardowns) for n in names}
        func(**kwargs)
    finally:
        for gen in reversed(teardowns):
            try:
                next(gen)
            except StopIteration:
                pass


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    keyword = None
    paths: list[str] = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "-k" and i + 1 < len(argv):
            keyword = argv[i + 1]
            i += 2
            continue
        if not arg.startswith("-"):
            paths.append(arg.split("::")[0])
        i += 1

    sys.path.insert(0, str(PROJECT))
    install_shim()

    base_fixtures: dict[str, Callable[..., Any]] = {}
    conftest = PROJECT / "tests" / "conftest.py"
    if conftest.exists():
        base_fixtures.update(_fixtures_of(_load_module(conftest)))

    passed, failed, skipped = 0, [], []
    for path in _collect_files(paths):
        rel = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
        try:
            module = _load_module(path)
        except Exception:  # noqa: BLE001
            failed.append((f"{rel} (import)", traceback.format_exc()))
            print("E", end="", flush=True)
            continue
        fixtures = {**base_fixtures, **_fixtures_of(module)}
        items: list[tuple[str, Callable[..., Any], bool]] = []
        for name, obj in vars(module).items():
            if name.startswith("test") and inspect.isfunction(obj) and not getattr(obj, "_mini_fixture", False):
                items.append((name, obj, False))
            elif name.startswith("Test") and inspect.isclass(obj):
                for mname, meth in vars(obj).items():
                    if mname.startswith("test") and inspect.isfunction(meth):
                        items.append((f"{name}::{mname}", getattr(obj(), mname), False))
        for name, func, skip_self in items:
            for label, params in _expand(func):
                test_id = f"{rel}::{name}{label}"
                if keyword and keyword not in test_id:
                    continue
                try:
                    _run_one(func, params, fixtures, skip_self)
                except SkipTest as exc:
                    skipped.append((test_id, str(exc)))
                    print("s", end="", flush=True)
                except UnsupportedFixture as exc:
                    skipped.append((test_id, f"fixture '{exc}' non supportata dal runner di riserva: usate pytest"))
                    print("s", end="", flush=True)
                except Exception:  # noqa: BLE001
                    failed.append((test_id, traceback.format_exc(limit=-3)))
                    print("F", end="", flush=True)
                else:
                    passed += 1
                    print(".", end="", flush=True)
    print()

    for test_id, tb in failed:
        print(f"\n___ FALLITO: {test_id} ___\n{tb}")
    for test_id, reason in skipped:
        print(f"SALTATO {test_id}: {reason}")
    total = passed + len(failed) + len(skipped)
    print(f"\n[mini_pytest] {passed} passati, {len(failed)} falliti, {len(skipped)} saltati (totale {total})")
    for test_id, _ in failed:
        print(f"FAILED {test_id}")
    if total == 0:
        return 5
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
