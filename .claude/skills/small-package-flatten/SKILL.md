---
name: small-package-flatten
description: small-package-check, max_other_files, package, __init__.py, flatten, move module up, subpackage, excluded_paths, package directory, other .py file
---

# Small package flatten

- `small-package-check` flags a package directory whose other `.py` files (excluding `__init__.py`, excluding subdirectories) number at most `max_other_files`. The default is 1, so a package with 0 or 1 other files fails.
- Purpose: prevent a redundant depth increase. A package made of `__init__.py` and a single module adds an import level for no benefit, so the module belongs directly in the parent package.
- Fix a flagged package by moving its modules up to the parent package. Do not add `excluded_paths` or any other exclusion for `small-package-check`; the hook rejects `excluded_paths`, and the project decided against exclusions for it.
- A package whose only content is subpackages counts as 0 other files, so it is flagged too. Move the subpackage up one level as well.
- When a package is removed, delete its `__init__.py` and the directory. Do not leave a shim module at the old path.
- A folder is flagged only when every entry in it is a `.py` file. Any subfolder or non-`.py` file exempts it, and `__init__.py` is not required (v3.38.0 rule).
- Update every import of the moved module to its new path, in the parent `__init__.py` and in every importer. Import public names from the package `__init__.py`.
