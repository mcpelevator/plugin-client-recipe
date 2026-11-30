# mcpelevator client recipe

This static plugin adds a client configuration with `url` and `token` fields to **Add to client**. Its two grants read the selected endpoint URL and insert a credential placeholder. It contains no worker and never receives a token.

## Reproduce the release

Install the gateway's Python SDK at the revision used for v0.1.0.

```sh
uv tool install 'git+https://github.com/pacnpal/mcpelevator.git@af8ac2f494f33b43c28146b8eccf95ad89b4af15#subdirectory=backend/sdk'
mcpe-recipe validate recipe.json
mcpe-recipe pack recipe.json > plugin.mcpe.json
python3 test_recipe.py plugin.mcpe.json
```

Enable immutable releases in this repository’s Settings → General → Releases before publishing. Draft a release at the source commit, attach the packed file, and publish the matching `vX.Y.Z` tag. Issues and updates belong here. Tooling and recipe are MIT licensed.

## Install

In Settings → Plugins choose **Install from GitHub** and enter this repository’s URL. Select v0.1.0, stage it, check the digest and grants, and approve. For an offline gateway, download the asset from the release and check its SHA-256 against the registry record or the GitHub asset digest. Place it under the read-only mount as `io.github.pacnpal/client-recipe.json` and approve it in Settings. Open **Add to client** for a Server or group to use the recipe.
