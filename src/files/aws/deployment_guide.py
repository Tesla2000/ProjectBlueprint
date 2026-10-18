from __future__ import annotations

from pathlib import Path
from typing import Literal

from src.files._base import FileBase
from src.files._types import FileType


class DeploymentGuide(FileBase):
    type: Literal[FileType.DEPLOYMENT_GUIDE] = FileType.DEPLOYMENT_GUIDE
    relative_path: Path = Path("DEPLOYMENT.md")
    content: str = """\
# Deployment

Hosting: private S3 bucket behind CloudFront (HTTPS, HTTP/3, gzip/brotli) with a
free ACM certificate. No Route 53, no servers, no per-month fixed fee; the cost
is pay-per-use and is covered by the CloudFront always-free tier
(1 TB transfer, 10M requests per month) for a small site.

## Requirements

- AWS CLI v2 logged in to the target account (`aws configure` or `aws sso login`)
- A domain whose DNS you can edit

## Deploy

```bash
bash deploy.sh
```

The script is idempotent; run it again after every change to `site/`.

## Domain steps (the only manual part)

1. First run: when the script prints the certificate validation `CNAME`,
   add it at your DNS provider. The script continues by itself once it is
   validated.
2. At the end the script prints the CloudFront domain. Add a `CNAME` from
   your domain to it. For an apex domain (no subdomain) use the `ALIAS`/`ANAME`
   record type if your provider supports it, otherwise use `www.` instead.

## Layout

- `site/index.html` is the whole site (HTML, CSS and JS in one file); everything in `site/` is uploaded as is
- `infra/stack.yaml` is the CloudFormation stack (S3, CloudFront, access policy)
"""
