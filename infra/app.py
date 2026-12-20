from __future__ import annotations

import os
import aws_cdk as cdk
from shaadi_stack import ShaadiSolverStack

app = cdk.App()

# Single selected Region per AWS project settings (defaults to ap-south-1 from ~/.aws/config)
region = app.node.try_get_context("region") or os.environ.get("CDK_DEFAULT_REGION", "ap-south-1")
account = os.environ.get("CDK_DEFAULT_ACCOUNT")

ShaadiSolverStack(
    app,
    "ShaadiSolverStack",
    env=cdk.Environment(account=account, region=region),
)

app.synth()
