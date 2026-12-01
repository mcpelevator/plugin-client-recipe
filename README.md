# Example client recipe

[example-recipe/plugin.yml](example-recipe/plugin.yml) is the entire plugin. It defines the publisher namespace, name, version, support details and configuration for a static MCP client recipe. The two grants read the selected endpoint URL and insert a token placeholder.

In **Settings → Plugins → Install from GitHub**, enter `mcpelevator/plugin-client-recipe`, choose **Find plugins**, select **io.github.mcpelevator/example-recipe**, and stage it. Compare the version and grants, then approve. Open **Add to client** on a Server or group to use it.

To publish an update, edit the YAML, increase its version, and merge the change to the default branch. The repository URL stays the same. A repository can contain additional plugins, each with YAML in its own top-level folder.

The pre-transfer `io.github.pacnpal/client-recipe` pilot was withdrawn. The maintained first-party recipe is `org.mcpelevator/client-recipe` in the [official collection](https://github.com/mcpelevator/official-plugins). Each package ID has its own local approval.

## Use this as an independent example registry

Add `mcpelevator/plugin-client-recipe` in **Settings → Plugins → Add registry**. Its [version 2 index](v2/index.json) reviews the same YAML example and package digest that a direct install discovers. Browse the new registry, stage the example, and compare the displayed reviewer and grants before approving. The historical v1 directory records the previous pilot.
