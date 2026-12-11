import importlib
import sys

for _module_name in (
    "constants_classes",
    "exceptions",
    "utils",
    "repository_layout",
    "branch",
    "clone",
    "commit",
    "config",
    "diff",
    "help",
    "init",
    "log",
    "merge",
    "open",
    "publish",
    "pull",
    "push",
    "reset",
    "revert",
    "status",
    "switch",
):
    _module = importlib.import_module(f"avora._internal.{_module_name}")
    setattr(sys.modules["avora"], _module_name, _module)
    sys.modules[f"avora.{_module_name}"] = _module

from avora._internal.constants_classes import AvoraConstants, ErrorWrappers
from avora._internal.exceptions import AvoraException
from avora._internal.repository_layout import (
    RepositoryData,
    RepositoryIO,
    RepositoryPaths,
    RepositoryStatus,
    RepositoryWrite,
    TargetBranch,
)
