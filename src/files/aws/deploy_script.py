from __future__ import annotations

from pathlib import Path
from typing import Literal

from src.files._base import FileBase
from src.files._types import FileType

_DOMAIN_PLACEHOLDER = "__DOMAIN__"


class DeployScript(FileBase):
    type: Literal[FileType.DEPLOY_SCRIPT] = FileType.DEPLOY_SCRIPT
    relative_path: Path = Path("deploy.sh")
    domain: str
    content: str = """\
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

DOMAIN="__DOMAIN__"
STACK="${DOMAIN//./-}"
REGION="us-east-1"

CERT_ARN=$(aws acm list-certificates --region "$REGION" \\
  --query "CertificateSummaryList[?DomainName=='$DOMAIN'].CertificateArn | [0]" \\
  --output text)
if [ "$CERT_ARN" = "None" ]; then
  CERT_ARN=$(aws acm request-certificate --region "$REGION" \\
    --domain-name "$DOMAIN" --validation-method DNS \\
    --query CertificateArn --output text)
fi

RECORD="None"
while [ "$RECORD" = "None" ]; do
  sleep 5
  RECORD=$(aws acm describe-certificate --region "$REGION" \\
    --certificate-arn "$CERT_ARN" \\
    --query "Certificate.DomainValidationOptions[0].ResourceRecord.[Name,Value]" \\
    --output text)
done
echo "Add this DNS record at your domain provider (type CNAME):"
echo "$RECORD" | awk '{print "  name:  " $1 "\\n  value: " $2}'
echo "Waiting for the certificate to be validated (can take up to 30 minutes)..."
aws acm wait certificate-validated --region "$REGION" --certificate-arn "$CERT_ARN"

aws cloudformation deploy --region "$REGION" --stack-name "$STACK" \\
  --template-file infra/stack.yaml --no-fail-on-empty-changeset \\
  --parameter-overrides "DomainName=$DOMAIN" "CertificateArn=$CERT_ARN"

output() {
  aws cloudformation describe-stacks --region "$REGION" --stack-name "$STACK" \\
    --query "Stacks[0].Outputs[?OutputKey=='$1'].OutputValue" --output text
}

aws s3 sync site "s3://$(output BucketName)" --delete
aws cloudfront create-invalidation --distribution-id "$(output DistributionId)" \\
  --paths "/*" > /dev/null

echo "Deployed. Point $DOMAIN at the CDN with a CNAME (ALIAS/ANAME for an apex domain):"
echo "  value: $(output DistributionDomain)"
"""

    def _get_content(self, _: Path) -> str:
        return self.content.replace(_DOMAIN_PLACEHOLDER, self.domain)
