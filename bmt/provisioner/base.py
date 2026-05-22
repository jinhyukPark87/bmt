from typing import Dict, Any


class Provisioner:
    """Provisioner interface. CDK is primary; Terraform via separate implementations."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config

    def provision(self) -> Dict[str, Any]:
        raise NotImplementedError()

    def destroy(self) -> Dict[str, Any]:
        raise NotImplementedError()
