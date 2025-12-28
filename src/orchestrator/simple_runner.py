from src.core.execution_context import ExecutionContext


def run_pattern(pattern, state, context: ExecutionContext):
    context.metadata.pattern_name = pattern.name
    context.metadata.step += 1
    return pattern.execute(state, context)
