"""Check the output of the SDK pack command for this static client."""
import json
import sys
from pathlib import Path

package = json.loads(Path(sys.argv[1]).read_bytes())
assert package["id"] == "io.github.mcpelevator"
assert package["requests"] == ["endpoint.url", "credential.placeholder"]
assert package["contributes"] == [{
    "point": "client.recipe@1", "id": "example-recipe",
    "urlField": "url", "credentialField": "token",
}]
assert "worker" not in package
