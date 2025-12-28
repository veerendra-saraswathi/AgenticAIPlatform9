from abc import ABC, abstractmethod
from typing import Dict, Any
from .execution_context import ExecutionContext


class AgenticPattern(ABC):
    """
    Canonical interface for ALL agentic patterns.
    """

    name: str
    version: str = "v1"

    @abstractmethod
    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:
        """
        Execute the pattern.

        Rules:
        - Must return a NEW state dict
        - Must NOT mutate context
        - Must be deterministic given inputs
        """
        pass
