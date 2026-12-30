---
name: small-package-flatten
description: small-package-check, max_other_files, package, __init__.py, flatten, move module up, subpackage, excluded_paths, package directory, other .py file
---

# Small package flatten

- `small-package-check` flags a package directory whose other `.py` files (excluding `__init__.py`, excluding subdirectories) number at most `max_other_files`. The default is 1, so a package with 0 or 1 other files fails.
- Fix a flagged package by moving its modules up to the parent package. Do not add `excluded_paths` or any other exclusion for `small-package-check`; the hook rejects `excluded_paths`, and the project decided against exclusions for it.
- A package whose only content is subpackages counts as 0 other files, so it is flagged too. Move the subpackage up one level as well.
- When a package is removed, delete its `__init__.py` and the directory. Do not leave a shim module at the old path.
- A directory with no `__init__.py` is not treated as a package by the check. A top-level package with no parent (such as `src`) that is flagged is fixed by removing its empty `__init__.py`, not by moving its modules.
- Update every import of the moved module to its new path, in the parent `__init__.py` and in every importer. Import public names from the package `__init__.py`.
