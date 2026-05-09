# Agent Builder Setup Bundle (AG-002 to AG-006)

This file maps the tracker tasks to the prepared repo assets so you can configure Elastic Agent Builder quickly.

## AG-002: Create Agent + Prompt

- Agent Name: `Bengaluru Pet Rescue Coordinator`
- Suggested Template: `Custom` or `Search Assistant`
- Prompt Source: `config/agent_prompt.md`

## AG-003: Configure Bedrock

Use the same working settings we validated in this repo:

- Provider: `AWS Bedrock`
- Region: `us-west-2`
- Model ID: `anthropic.claude-3-5-haiku-20241022-v1:0`
- Max tokens: `1024`
- Temperature: `0.7`
- Top P: `0.9`

Note:
- The old tracker model `anthropic.claude-3-5-sonnet-20241022-v2:0` is retired.
- `claude-3-5-haiku` is already validated via live `invoke_model`.

## AG-004 and AG-005: Define Tools

Tool definitions are available in:

- `config/agent_tools.json`

Included tools:

- `find_emergency_vets`
- `search_adoptable_pets`
- `find_rescuers`

## AG-006: Connect Tools to Agent

Attach all tools from `config/agent_tools.json` to the agent in Agent Builder.
Set the Elasticsearch index to `bengaluru-pet-rescue`.

If your Agent Builder UI supports query templates directly, paste the JSON templates as-is.
