from typing import Dict, Any, Tuple
import jsonschema

# default basic schema
# you can replace per use case

DEFAULT_SCHEMA = {
    "type": "object",
    "properties": {
        "answer": {"type": "string"},
        "sources": {
            "type": "array",
            "items": {"type": "string"},
        },
    },
    "required": ["answer"],
}


def validate_payload(data: Any, schema: Dict = None) -> Tuple[bool, str]:
    schema = schema or DEFAULT_SCHEMA
    try:
        jsonschema.validate(instance=data, schema=schema)
        return True, ""
    except jsonschema.ValidationError as e:
        return False, str(e.message)
