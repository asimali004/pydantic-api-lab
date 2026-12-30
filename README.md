# Pydantic: Data Contracts from Zero to Advanced

**Version-pinned workshop:** `pydantic==2.13.4` · **Practical project:** ProcureLedger · Versioned Procurement Event Replay

[Open notebook](pydantic-data-contracts-from-zero-to-advanced.ipynb) · [Kaggle notebook](https://www.kaggle.com/code/syedasimalishah/pydantic-data-contracts-from-zero-to-advanced) · [Offline HTML](api-tree.html) · [13-library hub](https://github.com/asimali004/ai-engineering-api-notebooks)

[![Pydantic API tree — click to explore](api-tree-preview.svg)](https://asimali004.github.io/ai-engineering-api-notebooks/pydantic.html)

**[Launch the interactive API map](https://asimali004.github.io/ai-engineering-api-notebooks/pydantic.html)** — expand branches, search sections and inspect the learning tree.

## What is inside?

| Artifact | Purpose |
| --- | --- |
| [pydantic-data-contracts-from-zero-to-advanced.ipynb](pydantic-data-contracts-from-zero-to-advanced.ipynb) | Exact released workshop; examples, fixtures, references and limitations. |
| [api-tree.html](api-tree.html) | Standalone expandable interactive study map, usable offline in a browser. |
| [project.py](project.py) | New original practical application. |
| [test_project.py](test_project.py) | Local deterministic validation suite. |
| [requirements.txt](requirements.txt) | Project dependencies at tested versions. |

Local validation examples; optional integrations are separately scoped. 756 directly demonstrated and 698 shape/trace fixtures; 13 exact direct-reference gaps documented. The tree below reflects the workshop's actual instructional structure and selected API symbols from source code. It is not an exhaustive API-coverage guarantee. Fixture and gated entries are explicitly labeled. See the notebook for the complete version-specific ledger and exact limitations.

## Practical project: ProcureLedger · Versioned Procurement Event Replay

Use Python 3.12 (tested here), a fresh virtual environment, and free package installation. The demonstration and tests need no internet after setup. They use original synthetic data, no keys, no hosted inference and no telemetry.

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
python -m pip install -r requirements.txt
python project.py
python -m unittest -v test_project.py
```

### Problem
A procurement stream changes schema over time, and valid individual messages can still conflict with order state. ProcureLedger migrates legacy v1 exact decimal strings to v2 integer minor units, validates discriminated order/receipt/cancellation events and replays them into a deterministic ledger.

- **Validation:** strict frozen models, nested version and event-kind discriminators, timezone-aware timestamps, integer money, field and cross-field validators, context-free error codes.
- **Migration:** the legacy fixed decimal string uses `Decimal` to become exact integer cents. Input v2 budget constraints reject orders above an approved budget, when provided. Schema and canonical serialization omit computed read-only fields on the event wire.
- **State:** monotonic sequence and timestamps, no excess receipts or cancelling partially received orders, terminal state protection, identical event-ID retry deduplication, conflicting repeated IDs rejected. Invalid events do not mutate state, so a corrected sequence can replay.
- **Scope:** entirely in-memory and single-process, bounded 512 KiB input and 16 KiB records, synthetic demo. Production requires durable transactions, tenant boundaries, authenticated event identity, concurrent-writer locking and dead-letter retention; this is not a procurement or financial service.

### Run
`python project.py` runs the five reproducible synthetic events. `python project.py --schema` emits the versioned JSON Schema, or `python project.py events.jsonl` reads a small UTF-8 JSONL file containing one supported event object per line. Input example:

```json
{"event_id":"EV-01","order_id":"PO-01","schema_version":"1","kind":"ordered","sequence":1,"occurred_at":"2026-01-10T09:00:00Z","quantity":4,"unit_price":"12.50","currency":"USD"}
```

```text
accepted = 3
duplicates = 1
rejected line 4: over_receipt
PO-01: complete; received 4 / ordered 4; total_value_cents 5000 USD
```

The tests exercise exact money migration, strict JSON mode including bool/float/string rejections, JSON Schema discriminator, computed-field omission, budget/timestamp constraints, extras and duplicate keys, idempotency/conflict handling, sequence gaps, immutable terminal state, rollback/repair, and absence of raw rejected inputs from error reports. Tests patch socket connections to forbid network access.


**Verified output:** 5 synthetic event lines → 3 accepted, 1 duplicate, 1 rejected; order PO-01 completes with 4/4 units and 5,000 USD cents. All 18 project tests passed in the pinned CPU environment.

## Expand the API study tree

Click each triangle to reveal the real notebook sections, symbols and evidence mode. There are 372 tree nodes including branches; this is a navigation count, not a coverage benchmark. Use the [interactive version](https://asimali004.github.io/ai-engineering-api-notebooks/pydantic.html) to search and navigate the map. Source-cell indexes refer to the released notebook, not the separate project.

<details open>
<summary><strong>Pydantic</strong></summary>


<details>
<summary><strong>Data model foundations</strong></summary>


<details>
<summary><strong>BaseModel: creation and type conversion</strong> — Notebook example · Section 01 · cell 4</summary>

<p>Annotated fields define a contract; validation may coerce compatible values by default. Invalid input raises a structured ValidationError.</p>

</details>

<details>
<summary><strong>Model validation entry points</strong> — Notebook example · Section 02 · cell 6</summary>

<p>Use model_validate with Python data; model_validate_json for JSON text; model_validate_strings for string-keyed structures. They are not exactly the same coercion mode.</p>

</details>

<details>
<summary><strong>Strict vs lax input</strong> — Notebook example · Section 03 · cell 8</summary>

<p>Strictness can be applied independently at field, model or validation-call level. Prefer strict validation when type coercion conceals malformed inputs.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 03</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>Strict</strong> — Notebook example · Section 03</summary>

<p>pydantic.Strict appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.Strict</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Fields, defaults, factories and constraints</strong> — Notebook example · Section 04 · cell 10</summary>

<p>Field metadata affects validation and schema. Default values are not necessarily validated unless requested; factories avoid shared mutable defaults.</p>

</details>

<details>
<summary><strong>Nested models and unions</strong> — Notebook example · Section 05 · cell 12</summary>

<p>Validation traverses nested objects and collections; use a discriminated union when variant keys differ.</p>

</details>

<details>
<summary><strong>Aliases and serialization names</strong> — Notebook example · Section 06 · cell 14</summary>

<p>Use different names for incoming payloads and outgoing payloads. AliasChoices and AliasPath support more than one legitimate input structure.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 06</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>AliasChoices</strong> — Notebook example · Section 06</summary>

<p>pydantic.AliasChoices appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AliasChoices</code></p>

</details>

<details>
<summary><strong>AliasGenerator</strong> — Notebook example · Section 06</summary>

<p>pydantic.AliasGenerator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AliasGenerator</code></p>

</details>

<details>
<summary><strong>AliasPath</strong> — Notebook example · Section 06</summary>

<p>pydantic.AliasPath appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AliasPath</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Built-in naming conventions</strong> — Notebook example · Section 07 · cell 16</summary>

<p>Use a common alias rule consistently across models. Test edge cases and avoid using a naming converter on user-facing prose.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 07</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>to_camel</strong> — Notebook example · Section 07</summary>

<p>pydantic.alias_generators.to_camel appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.alias_generators.to_camel</code></p>

</details>

<details>
<summary><strong>to_pascal</strong> — Notebook example · Section 07</summary>

<p>pydantic.alias_generators.to_pascal appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.alias_generators.to_pascal</code></p>

</details>

<details>
<summary><strong>to_snake</strong> — Notebook example · Section 07</summary>

<p>pydantic.alias_generators.to_snake appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.alias_generators.to_snake</code></p>

</details>

</details>

</details>

<details>
<summary><strong>ConfigDict policies: extras, frozen, assignment</strong> — Notebook example · Section 08 · cell 18</summary>

<p>Choose what to do with unknown fields. Frozen models prevent reassignment, not necessarily mutation of nested mutable objects. Validate assignment if the field can change.</p>

</details>

</details>

<details>
<summary><strong>Serialization, copying and custom validation</strong></summary>


<details>
<summary><strong>ConfigDict: attribute sources and string processing</strong> — Notebook example · Section 09 · cell 20</summary>

<p>Use from_attributes with objects you explicitly trust, and string processing for simple normalization. Keep connection-sensitive objects out of generic validation.</p>

</details>

<details>
<summary><strong>Model copies and construction bypass</strong> — Notebook example · Section 10 · cell 22</summary>

<p>model_copy can update without validation. model_construct bypasses validation altogether. Only use these for already-validated or trusted values.</p>

</details>

<details>
<summary><strong>Model dump options and JSON output</strong> — Notebook example · Section 11 · cell 24</summary>

<p>Use exclude_unset for patch payloads; exclude_none, exclude_defaults, include and exclude determine serialization fields. A Python dump is not always JSON-ready.</p>

</details>

<details>
<summary><strong>Private attributes, computed fields and post-init</strong> — Notebook example · Section 12 · cell 26</summary>

<p>Private attributes are implementation state, not input fields. Computed fields are included in serialization; model_post_init runs after validation.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 12</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>PrivateAttr</strong> — Notebook example · Section 12</summary>

<p>pydantic.PrivateAttr appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PrivateAttr</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Field validators before, after and wrap</strong> — Notebook example · Section 13 · cell 28</summary>

<p>Before validators normalize raw inputs, after validators see validated values, and wrap validators can control when validation occurs. Avoid silently swallowing genuine errors.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 13</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>field_validator</strong> — Notebook example · Section 13</summary>

<p>pydantic.field_validator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.field_validator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Model validators across fields</strong> — Notebook example · Section 14 · cell 30</summary>

<p>Use model_validator for constraints crossing fields. After validators get an instance; before validators can normalize raw mappings.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 14</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>model_validator</strong> — Notebook example · Section 14</summary>

<p>pydantic.model_validator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.model_validator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Functional validator metadata</strong> — Notebook example · Section 15 · cell 32</summary>

<p>Annotated binds reusable normalizers and domain checks to types without repeating the class decorator. PlainValidator bypasses internal validation and must be used carefully.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 15</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>AfterValidator</strong> — Notebook example · Section 15</summary>

<p>pydantic.AfterValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AfterValidator</code></p>

</details>

<details>
<summary><strong>BeforeValidator</strong> — Notebook example · Section 15</summary>

<p>pydantic.BeforeValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.BeforeValidator</code></p>

</details>

<details>
<summary><strong>PlainValidator</strong> — Notebook example · Section 15</summary>

<p>pydantic.PlainValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PlainValidator</code></p>

</details>

<details>
<summary><strong>WrapValidator</strong> — Notebook example · Section 15</summary>

<p>pydantic.WrapValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.WrapValidator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Validation context and structured errors</strong> — Notebook example · Section 16 · cell 34</summary>

<p>Pass explicit context to validation instead of reading global mutable state. Use structured error locations and error types in tests.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 16</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>field_validator</strong> — Notebook example · Section 16</summary>

<p>pydantic.field_validator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.field_validator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Serializers: field and model decorators</strong> — Notebook example · Section 17 · cell 36</summary>

<p>Serialization can represent a validated value differently for an outbound contract. Keep the Python value meaningful internally.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 17</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>field_serializer</strong> — Notebook example · Section 17</summary>

<p>pydantic.field_serializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.field_serializer</code></p>

</details>

<details>
<summary><strong>model_serializer</strong> — Notebook example · Section 17</summary>

<p>pydantic.model_serializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.model_serializer</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Serializers, generics and type adapters</strong></summary>


<details>
<summary><strong>PlainSerializer, WrapSerializer, SerializeAsAny</strong> — Notebook example · Section 18 · cell 38</summary>

<p>SerializeAsAny can expose subclass fields deliberately. This may include sensitive attributes; default base-class serialization may be safer across trust boundaries.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 18</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>PlainSerializer</strong> — Notebook example · Section 18</summary>

<p>pydantic.PlainSerializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PlainSerializer</code></p>

</details>

<details>
<summary><strong>WrapSerializer</strong> — Notebook example · Section 18</summary>

<p>pydantic.WrapSerializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.WrapSerializer</code></p>

</details>

</details>

</details>

<details>
<summary><strong>RootModel and dynamic model creation</strong> — Notebook example · Section 19 · cell 40</summary>

<p>Use RootModel for top-level values that are not objects (such as a JSON array). create_model builds a schema from controlled, trusted field definitions.</p>

</details>

<details>
<summary><strong>Generic models and model_rebuild</strong> — Notebook example · Section 20 · cell 42</summary>

<p>Generic data envelopes preserve the parameterized payload type. Resolve forward references after declarations when required.</p>

</details>

<details>
<summary><strong>TypeAdapter: validate and serialize arbitrary types</strong> — Notebook example · Section 21 · cell 44</summary>

<p>TypeAdapter supports lists, unions, primitives and structured types without wrapping them in artificial models. Python-mode dumps and JSON-mode dumps differ.</p>

</details>

<details>
<summary><strong>Dataclasses and function arguments</strong> — Notebook example · Section 22 · cell 46</summary>

<p>Pydantic dataclasses add validation to familiar dataclass objects. validate_call validates function arguments and optionally return values.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 22</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>rebuild_dataclass</strong> — Notebook example · Section 22</summary>

<p>pydantic.dataclasses.rebuild_dataclass appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.dataclasses.rebuild_dataclass</code></p>

</details>

<details>
<summary><strong>validate_call</strong> — Notebook example · Section 22</summary>

<p>pydantic.validate_call appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.validate_call</code></p>

</details>

<details>
<summary><strong>is_pydantic_dataclass</strong> — Notebook example · Section 22</summary>

<p>pydantic.dataclasses.is_pydantic_dataclass appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.dataclasses.is_pydantic_dataclass</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Standard and specialized types</strong></summary>


<details>
<summary><strong>Constraint aliases: numeric and collection</strong> — Notebook example · Section 23 · cell 48</summary>

<p>Use ready-made constraints or Annotated Field. Factories are supported in this pin, though annotated types are often easier for static analyzers.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 23</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>conint</strong> — Notebook example · Section 23</summary>

<p>pydantic.conint appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.conint</code></p>

</details>

<details>
<summary><strong>confloat</strong> — Notebook example · Section 23</summary>

<p>pydantic.confloat appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.confloat</code></p>

</details>

<details>
<summary><strong>condecimal</strong> — Notebook example · Section 23</summary>

<p>pydantic.condecimal appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.condecimal</code></p>

</details>

<details>
<summary><strong>conbytes</strong> — Notebook example · Section 23</summary>

<p>pydantic.conbytes appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.conbytes</code></p>

</details>

<details>
<summary><strong>conlist</strong> — Notebook example · Section 23</summary>

<p>pydantic.conlist appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.conlist</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Dates and time zones</strong> — Notebook example · Section 24 · cell 50</summary>

<p>A date is not a timestamp; aware datetimes include timezone information. For past/future constraints use values relative to execution so tests do not age out.</p>

</details>

<details>
<summary><strong>UUID versions</strong> — Notebook example · Section 25 · cell 52</summary>

<p>UUID version tags constrain the embedded version bits. These examples use fictional fixed UUIDs with known version bits; no identifiers are generated for real people.</p>

</details>

<details>
<summary><strong>Paths and local file types</strong> — Notebook example · Section 26 · cell 54</summary>

<p>Validation depends on the current filesystem. Create temporary files/directories; never inspect arbitrary system paths in a tutorial.</p>

</details>

<details>
<summary><strong>URLs: validation without network access</strong> — Notebook example · Section 27 · cell 56</summary>

<p>URL types parse and constrain schemes. Syntax validity never implies a reachable service or safe request destination. All host names below are fictional .invalid placeholders.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 27</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>UrlConstraints</strong> — Notebook example · Section 27</summary>

<p>pydantic.UrlConstraints appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.UrlConstraints</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Database DSN families</strong> — Notebook example · Section 28 · cell 58</summary>

<p>A DSN is a connection descriptor, not evidence of a working database. These fictional URLs are parsed only and no database connections are attempted.</p>

</details>

<details>
<summary><strong>IPv4 and IPv6 syntax types</strong> — Notebook example · Section 29 · cell 60</summary>

<p>Pydantic delegates IP address parsing to Python ipaddress. This validates syntax, not reachability or access permissions. Use reserved example addresses.</p>

</details>

<details>
<summary><strong>JSON strings and secret types</strong> — Notebook example · Section 30 · cell 62</summary>

<p>Json parses embedded JSON before further validation. Secret types mask values in representations, but they are not encrypted storage and must not be intentionally logged.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 30</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>SecretStr</strong> — Notebook example · Section 30</summary>

<p>pydantic.SecretStr appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.SecretStr</code></p>

</details>

<details>
<summary><strong>SecretBytes</strong> — Notebook example · Section 30</summary>

<p>pydantic.SecretBytes appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.SecretBytes</code></p>

</details>

<details>
<summary><strong>get_secret_value</strong> — Notebook example · Section 30</summary>

<p>pydantic.SecretStr.get_secret_value appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.SecretStr.get_secret_value</code></p>

</details>

<details>
<summary><strong>pydantic.SecretBytes.get_secret_value</strong> — Notebook example · Section 30</summary>

<p>pydantic.SecretBytes.get_secret_value appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.SecretBytes.get_secret_value</code></p>

</details>

</details>

</details>

<details>
<summary><strong>ByteSize and finite values</strong> — Notebook example · Section 31 · cell 64</summary>

<p>ByteSize parses human-readable units. Decimal and binary prefixes differ, so choose deliberately.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 31</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>to</strong> — Notebook example · Section 31</summary>

<p>pydantic.SecretBytes.to appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.SecretBytes.to</code></p>

</details>

<details>
<summary><strong>human_readable</strong> — Notebook example · Section 31</summary>

<p>pydantic.SecretBytes.human_readable appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.SecretBytes.human_readable</code></p>

</details>

<details>
<summary><strong>AllowInfNan</strong> — Notebook example · Section 31</summary>

<p>pydantic.AllowInfNan appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AllowInfNan</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Encoded values and advanced validation</strong></summary>


<details>
<summary><strong>Base64 representations</strong> — Notebook example · Section 32 · cell 66</summary>

<p>Base64 transforms bytes to transportable text; it provides no confidentiality or authenticity. Use fictional payloads only.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 32</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>decode</strong> — Notebook example · Section 32</summary>

<p>pydantic.Base64Encoder.decode appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.Base64Encoder.decode</code></p>

</details>

<details>
<summary><strong>encode</strong> — Notebook example · Section 32</summary>

<p>pydantic.Base64Encoder.encode appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.Base64Encoder.encode</code></p>

</details>

<details>
<summary><strong>EncodedBytes</strong> — Notebook example · Section 32</summary>

<p>pydantic.EncodedBytes appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.EncodedBytes</code></p>

</details>

<details>
<summary><strong>EncodedStr</strong> — Notebook example · Section 32</summary>

<p>pydantic.EncodedStr appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.EncodedStr</code></p>

</details>

</details>

</details>

<details>
<summary><strong>SkipValidation and InstanceOf</strong> — Notebook example · Section 33 · cell 68</summary>

<p>SkipValidation intentionally bypasses validation: useful only when another trusted step guarantees the value. InstanceOf validates existing Python object types.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 33</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>ValidateAs</strong> — Notebook example · Section 33</summary>

<p>pydantic.ValidateAs appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.ValidateAs</code></p>

</details>

<details>
<summary><strong>x</strong> — Notebook example · Section 33</summary>

<p>pydantic.SecretBytes.x appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.SecretBytes.x</code></p>

</details>

</details>

</details>

<details>
<summary><strong>FailFast and OnErrorOmit</strong> — Notebook example · Section 34 · cell 70</summary>

<p>FailFast limits list error collection; OnErrorOmit skips invalid elements and can conceal data quality failures. Prefer reporting rejected rows when data loss matters.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 34</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>FailFast</strong> — Notebook example · Section 34</summary>

<p>pydantic.FailFast appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.FailFast</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Tagged callable discriminators</strong> — Notebook example · Section 35 · cell 72</summary>

<p>Custom discriminator functions can map diverse input shapes to a union branch. Account for class instances during serialization as well as dictionaries during validation.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 35</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>Discriminator</strong> — Notebook example · Section 35</summary>

<p>pydantic.Discriminator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.Discriminator</code></p>

</details>

<details>
<summary><strong>Tag</strong> — Notebook example · Section 35</summary>

<p>pydantic.Tag appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.Tag</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Schema generation and metadata</strong></summary>


<details>
<summary><strong>JSON Schema customization</strong> — Notebook example · Section 36 · cell 74</summary>

<p>WithJsonSchema controls the generated schema representation, not the validation behavior. Schema docs and actual acceptance rules should still agree.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 36</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>models_json_schema</strong> — Notebook example · Section 36</summary>

<p>pydantic.json_schema.models_json_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.models_json_schema</code></p>

</details>

<details>
<summary><strong>WithJsonSchema</strong> — Notebook example · Section 36</summary>

<p>pydantic.WithJsonSchema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.WithJsonSchema</code></p>

</details>

<details>
<summary><strong>model_json_schema</strong> — Notebook example · Section 36</summary>

<p>pydantic.json_schema.model_json_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.model_json_schema</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Schema generation via public hooks</strong> — Notebook example · Section 37 · cell 76</summary>

<p>A custom low-level core schema allows a new adapter around a known primitive. Do not use private implementation attributes when documented hooks are sufficient.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 37</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>list_schema</strong> — Notebook example · Section 37</summary>

<p>pydantic_core.core_schema.list_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.list_schema</code></p>

</details>

<details>
<summary><strong>SchemaValidator</strong> — Notebook example · Section 37</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

<details>
<summary><strong>SchemaSerializer</strong> — Notebook example · Section 37</summary>

<p>pydantic_core.SchemaSerializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaSerializer</code></p>

</details>

<details>
<summary><strong>int_schema</strong> — Notebook example · Section 37</summary>

<p>pydantic_core.core_schema.int_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.int_schema</code></p>

</details>

<details>
<summary><strong>GetPydanticSchema</strong> — Notebook example · Section 37</summary>

<p>pydantic.GetPydanticSchema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.GetPydanticSchema</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Low-level core errors and JSON parsing</strong> — Notebook example · Section 38 · cell 78</summary>

<p>pydantic-core powers Pydantic validation. Direct usage is advanced; choose BaseModel or TypeAdapter unless you need custom schema integration.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 38</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>from_json</strong> — Notebook example · Section 38</summary>

<p>pydantic_core.from_json appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.from_json</code></p>

</details>

<details>
<summary><strong>to_jsonable_python</strong> — Notebook example · Section 38</summary>

<p>pydantic_core.to_jsonable_python appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.to_jsonable_python</code></p>

</details>

<details>
<summary><strong>PydanticCustomError</strong> — Notebook example · Section 38</summary>

<p>pydantic_core.PydanticCustomError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.PydanticCustomError</code></p>

</details>

<details>
<summary><strong>to_json</strong> — Notebook example · Section 38</summary>

<p>pydantic_core.to_json appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.to_json</code></p>

</details>

<details>
<summary><strong>AfterValidator</strong> — Notebook example · Section 38</summary>

<p>pydantic.AfterValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AfterValidator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>TypedDict configuration</strong> — Notebook example · Section 39 · cell 80</summary>

<p>with_config helps configure a standard-library typing construct without wrapping it in an unnecessary BaseModel. Use typing_extensions.TypedDict on Python 3.12.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 39</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>with_config</strong> — Notebook example · Section 39</summary>

<p>pydantic.with_config appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.with_config</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Safe ImportString demo</strong> — Notebook example · Section 40 · cell 82</summary>

<p>ImportString dynamically resolves import paths. Never accept untrusted import strings that could trigger arbitrary module imports; here the name is a known local stdlib symbol.</p>

</details>

<details>
<summary><strong>PaymentCardNumber syntax-only demo</strong> — Notebook example · Section 41 · cell 84</summary>

<p>A synthetic test number is used to demonstrate format checks, not processing a real payment. Luhn validation does not establish ownership or account validity.</p>

</details>

<details>
<summary><strong>Version and dependency metadata</strong> — Notebook example · Section 42 · cell 86</summary>

<p>Print exact library version and interpreter information to diagnose version drift. Separately installed extension packages are not proof of coverage of the principal package.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 42</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>version_info</strong> — Notebook example · Section 42</summary>

<p>pydantic.version.version_info appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.version.version_info</code></p>

</details>

</details>

</details>

<details>
<summary><strong>E-mail syntax types</strong> — Notebook example · Section 43 · cell 88</summary>

<p>EmailStr and NameEmail require email-validator. If available, validate syntax without making network-deliverability requests. The setup pins email-validator, and these examples deliberately avoid deliverability checks.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 43</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>validate_email</strong> — Notebook example · Section 43</summary>

<p>pydantic.networks.validate_email appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.networks.validate_email</code></p>

</details>

</details>

</details>

<details>
<summary><strong>FieldInfo and ComputedFieldInfo</strong> — Notebook example · Section 44 · cell 90</summary>

<p>FieldInfo describes annotation, defaults, alias, field metadata and schema behavior. Inspect public attributes rather than relying on internal Pydantic state.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 44</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>PrivateAttr</strong> — Notebook example · Section 44</summary>

<p>pydantic.PrivateAttr appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PrivateAttr</code></p>

</details>

<details>
<summary><strong>get_default</strong> — Notebook example · Section 44</summary>

<p>pydantic.PrivateAttr.get_default appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PrivateAttr.get_default</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Type adapter, handlers and schema core</strong></summary>


<details>
<summary><strong>Model JSON schema modes and metadata</strong> — Notebook example · Section 45 · cell 92</summary>

<p>Validation and serialization schemas can differ when computed fields or serializers change the representation. The core-schema attribute is included because the pinned reference documents it; applications should not mutate it.</p>

</details>

<details>
<summary><strong>TypeAdapter rebuild and core attributes</strong> — Notebook example · Section 46 · cell 94</summary>

<p>A TypeAdapter exposes the built validator, serializer and core schema. Rebuilding matters for deferred schema resolution, rather than each repeated validation.</p>

</details>

<details>
<summary><strong>ValidationInfo and wrapper handlers</strong> — Notebook example · Section 47 · cell 96</summary>

<p>Context, field name, mode and prior validated data are available to a validator. Wrap handlers let you call the built-in validator without replicating its type rules.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 47</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>field_validator</strong> — Notebook example · Section 47</summary>

<p>pydantic.field_validator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.field_validator</code></p>

</details>

<details>
<summary><strong>model_validator</strong> — Notebook example · Section 47</summary>

<p>pydantic.model_validator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.model_validator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Field serializer info and wrap handler</strong> — Notebook example · Section 48 · cell 98</summary>

<p>A wrap serializer can delegate standard serialization and transform the output. Its mode and field name provide context without inspecting private state.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 48</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>field_serializer</strong> — Notebook example · Section 48</summary>

<p>pydantic.field_serializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.field_serializer</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Custom schema hooks and handler contracts</strong> — Notebook example · Section 49 · cell 100</summary>

<p>The core schema handler lets custom annotated types delegate validation. The JSON schema handler converts a core schema to documentation metadata. Implement both in a small custom type.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 49</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>no_info_after_validator_function</strong> — Notebook example · Section 49</summary>

<p>pydantic_core.core_schema.no_info_after_validator_function appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.no_info_after_validator_function</code></p>

</details>

</details>

</details>

<details>
<summary><strong>GenerateJsonSchema and custom schema mode</strong> — Notebook example · Section 50 · cell 102</summary>

<p>Use an independently instantiated schema generator for each generation. Generator instances track references and should not be reused unexpectedly.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 50</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>GenerateJsonSchema</strong> — Notebook example · Section 50</summary>

<p>pydantic.json_schema.GenerateJsonSchema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.GenerateJsonSchema</code></p>

</details>

<details>
<summary><strong>generate</strong> — Notebook example · Section 50</summary>

<p>pydantic.json_schema.GenerateJsonSchema.generate appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.GenerateJsonSchema.generate</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Error classes and deterministic misuse examples</strong> — Notebook example · Section 51 · cell 104</summary>

<p>Distinguish invalid data from invalid schema definitions. The latter are programmer errors and should not be converted to ordinary bad-input responses.</p>

</details>

<details>
<summary><strong>Core schema constructors: primitive contracts</strong> — Notebook example · Section 52 · cell 106</summary>

<p>These constructors return core schema dictionaries. Validate representative values and check rejected types or ranges. This is lower-level than the daily BaseModel workflow.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 52</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>SchemaValidator</strong> — Notebook example · Section 52</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Core schema constructors: collections and composition</strong> — Notebook example · Section 53 · cell 108</summary>

<p>Low-level list, tuple, set, dictionary and composition constructors make validation behavior visible. Each sample is deterministic and small.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 53</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>SchemaValidator</strong> — Notebook example · Section 53</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

<details>
<summary><strong>validate_json</strong> — Notebook example · Section 53</summary>

<p>pydantic_core.SchemaValidator.validate_json appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator.validate_json</code></p>

</details>

<details>
<summary><strong>validate_python</strong> — Notebook example · Section 53</summary>

<p>pydantic_core.SchemaValidator.validate_python appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator.validate_python</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Core record schemas and recursive definitions</strong> — Notebook example · Section 54 · cell 110</summary>

<p>Typed dictionary fields define required or defaulted keys. Model and dataclass schema construction is an advanced integration mechanism. These examples are useful to understand how Pydantic builds schemas; normal apps should use high-level classes.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 54</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>SchemaValidator</strong> — Notebook example · Section 54</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Core tagged unions and function calls</strong> — Fixture · Section 55 · cell 112</summary>

<p>A tagged union maps a dictionary discriminator to a schema. Argument and call schemas validate function arguments before execution. All functions are deterministic local fixtures.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 55</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>ArgsKwargs</strong> — Fixture · Section 55</summary>

<p>pydantic_core.ArgsKwargs appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.ArgsKwargs</code></p>

</details>

<details>
<summary><strong>SchemaValidator</strong> — Fixture · Section 55</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Core validator handler variants</strong> — Notebook example · Section 56 · cell 114</summary>

<p>The core API distinguishes validators receiving validation info from those that do not. Wrap validators delegate to the next validator, plain validators supply their own full validation.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 56</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>SchemaValidator</strong> — Notebook example · Section 56</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Core serializers and configuration</strong></summary>


<details>
<summary><strong>Core serializer constructors</strong> — Notebook example · Section 57 · cell 116</summary>

<p>A serializer can alter representation without changing validation. Demonstrate deliberate plain/wrap/format/string serializers with known outputs.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 57</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>SchemaSerializer</strong> — Notebook example · Section 57</summary>

<p>pydantic_core.SchemaSerializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaSerializer</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Core URLs and public URL methods</strong> — Notebook example · Section 58 · cell 118</summary>

<p>The low-level URL objects retain parsed scheme and host information. These tests do not contact the addresses. MultiHostUrl supports comma-separated host lists.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 58</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>SchemaValidator</strong> — Notebook example · Section 58</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Core defaults, omission and controlled errors</strong> — Notebook example · Section 59 · cell 120</summary>

<p>Custom validators can communicate a deliberate omitted or defaulted value, and core error types allow stable error codes. Use omission only with an appropriate rejection ledger.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 59</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>PydanticUseDefault</strong> — Notebook example · Section 59</summary>

<p>pydantic_core.PydanticUseDefault appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.PydanticUseDefault</code></p>

</details>

<details>
<summary><strong>PydanticOmit</strong> — Notebook example · Section 59</summary>

<p>pydantic_core.PydanticOmit appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.PydanticOmit</code></p>

</details>

<details>
<summary><strong>PydanticKnownError</strong> — Notebook example · Section 59</summary>

<p>pydantic_core.PydanticKnownError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.PydanticKnownError</code></p>

</details>

<details>
<summary><strong>Some</strong> — Notebook example · Section 59</summary>

<p>pydantic_core.Some appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.Some</code></p>

</details>

<details>
<summary><strong>SchemaValidator</strong> — Notebook example · Section 59</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>ConfigDict: field naming and error paths</strong> — Notebook example · Section 60 · cell 122</summary>

<p>Alias policies determine acceptance and outbound names. loc_by_alias controls whether errors report the external or internal field name.</p>

</details>

<details>
<summary><strong>ConfigDict: normalization, defaults, and enum values</strong> — Notebook example · Section 61 · cell 124</summary>

<p>Configuration changes can affect every field. Be explicit about coercion and normalization, and test the exact resulting Python type.</p>

</details>

<details>
<summary><strong>ConfigDict: binary/temporal/float JSON modes</strong> — Notebook example · Section 62 · cell 126</summary>

<p>Use paired serialization and validation settings when an external format needs a different representation. Supported formats are pinned to this version.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 62</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>model_dump_json</strong> — Notebook example · Section 62</summary>

<p>pydantic.SecretBytes.model_dump_json appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.SecretBytes.model_dump_json</code></p>

</details>

</details>

</details>

<details>
<summary><strong>ConfigDict: arbitrary types and revalidation</strong> — Notebook example · Section 63 · cell 128</summary>

<p>Arbitrary types validate instance type rather than nested object state. Revalidation protects against mutated or bypass-constructed model instances.</p>

</details>

<details>
<summary><strong>ConfigDict: customized documentation</strong> — Notebook example · Section 64 · cell 130</summary>

<p>Schema metadata is a documentation contract. Change titles, extras and default-required behavior deliberately; example metadata does not alter validation itself.</p>

</details>

<details>
<summary><strong>ConfigDict: safer errors, regex choice, and URL paths</strong> — Notebook example · Section 65 · cell 132</summary>

<p>hide_input_in_errors affects rendered error text, not every structured representation. Python regex supports constructs that Rust regex does not. URL path preservation affects serialization, not authorization.</p>

</details>

<details>
<summary><strong>ConfigDict: remaining practical compatibility settings</strong> — Notebook example · Section 66 · cell 134</summary>

<p>These settings cover common legacy forms and schema behavior. Prefer explicit modern alias validation options for new code; cache settings affect performance, not semantics.</p>

</details>

</details>

<details>
<summary><strong>Compatibility, metadata and field introspection</strong></summary>


<details>
<summary><strong>Migration-only Pydantic v1-compatible names</strong> — Notebook example · Section 67 · cell 136</summary>

<p>The deprecated v2 compatibility functions are exercised for migration readers. Adopt model_validate, TypeAdapter, field_validator, model_validator, ConfigDict and modern schema methods instead.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 67</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>validator</strong> — Notebook example · Section 67</summary>

<p>pydantic.validator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.validator</code></p>

</details>

<details>
<summary><strong>root_validator</strong> — Notebook example · Section 67</summary>

<p>pydantic.root_validator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.root_validator</code></p>

</details>

<details>
<summary><strong>parse_obj_as</strong> — Notebook example · Section 67</summary>

<p>pydantic.parse_obj_as appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.parse_obj_as</code></p>

</details>

<details>
<summary><strong>schema_of</strong> — Notebook example · Section 67</summary>

<p>pydantic.schema_of appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.schema_of</code></p>

</details>

<details>
<summary><strong>schema_json_of</strong> — Notebook example · Section 67</summary>

<p>pydantic.schema_json_of appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.schema_json_of</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Custom EncoderProtocol implementation</strong> — Notebook example · Section 68 · cell 138</summary>

<p>Encoders must implement deterministic decoding, encoding and JSON format methods. Do not confuse transformations with encryption.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 68</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>EncodedBytes</strong> — Notebook example · Section 68</summary>

<p>pydantic.EncodedBytes appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.EncodedBytes</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Core schema reference shapes, part I: primitive and container types</strong> — Fixture · Section 69 · cell 140</summary>

<p>The tagged reference exposes TypedDict structural schema definitions. Construct real outputs using public functions, assert their declared field names, and retain an evidence map for the inventory. These are constructor-output fixtures, not an…</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 69</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>to_string_ser_schema</strong> — Fixture · Section 69</summary>

<p>pydantic_core.core_schema.to_string_ser_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.to_string_ser_schema</code></p>

</details>

<details>
<summary><strong>int_schema</strong> — Fixture · Section 69</summary>

<p>pydantic_core.core_schema.int_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.int_schema</code></p>

</details>

<details>
<summary><strong>str_schema</strong> — Fixture · Section 69</summary>

<p>pydantic_core.core_schema.str_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.str_schema</code></p>

</details>

<details>
<summary><strong>any_schema</strong> — Fixture · Section 69</summary>

<p>pydantic_core.core_schema.any_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.any_schema</code></p>

</details>

<details>
<summary><strong>none_schema</strong> — Fixture · Section 69</summary>

<p>pydantic_core.core_schema.none_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.none_schema</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Core schema reference shapes, part II: records and hooks</strong> — Fixture · Section 70 · cell 142</summary>

<p>Advanced schema builders expose the fields expected by model, record, dataclass, argument, validator and serializer types. The fixtures capture returned schema dictionary shape. When a sub-schema is not independently valid, its enclosing behavioral…</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 70</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>typed_dict_schema</strong> — Fixture · Section 70</summary>

<p>pydantic_core.core_schema.typed_dict_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.typed_dict_schema</code></p>

</details>

<details>
<summary><strong>int_schema</strong> — Fixture · Section 70</summary>

<p>pydantic_core.core_schema.int_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.int_schema</code></p>

</details>

<details>
<summary><strong>str_schema</strong> — Fixture · Section 70</summary>

<p>pydantic_core.core_schema.str_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.str_schema</code></p>

</details>

<details>
<summary><strong>typed_dict_field</strong> — Fixture · Section 70</summary>

<p>pydantic_core.core_schema.typed_dict_field appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.typed_dict_field</code></p>

</details>

<details>
<summary><strong>literal_schema</strong> — Fixture · Section 70</summary>

<p>pydantic_core.core_schema.literal_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.literal_schema</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Alias helper attributes and direct lookups</strong> — Notebook example · Section 71 · cell 144</summary>

<p>AliasPath uses recorded path components to locate nested values. AliasGenerator can derive validation and serialization naming rules as a tuple.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 71</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>AliasPath</strong> — Notebook example · Section 71</summary>

<p>pydantic.AliasPath appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AliasPath</code></p>

</details>

<details>
<summary><strong>AliasChoices</strong> — Notebook example · Section 71</summary>

<p>pydantic.AliasChoices appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AliasChoices</code></p>

</details>

<details>
<summary><strong>AliasGenerator</strong> — Notebook example · Section 71</summary>

<p>pydantic.AliasGenerator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AliasGenerator</code></p>

</details>

<details>
<summary><strong>generate_aliases</strong> — Notebook example · Section 71</summary>

<p>pydantic.AliasGenerator.generate_aliases appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AliasGenerator.generate_aliases</code></p>

</details>

<details>
<summary><strong>search_dict_for_path</strong> — Notebook example · Section 71</summary>

<p>pydantic.AliasPath.search_dict_for_path appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AliasPath.search_dict_for_path</code></p>

</details>

</details>

</details>

<details>
<summary><strong>FieldInfo metadata fixtures and factories</strong> — Fixture · Section 72 · cell 146</summary>

<p>Read documented field metadata from a genuine FieldInfo object. Standalone metadata construction only records configuration; a model or adapter must enforce validation. The factory taking validated prior fields is a separate behavioral example.</p>

</details>

<details>
<summary><strong>ComputedFieldInfo metadata fixture</strong> — Fixture · Section 73 · cell 148</summary>

<p>Computed metadata guides the serialization contract. Test both its accessor details and actual output under an alias.</p>

</details>

<details>
<summary><strong>Functional validator and serializer metadata objects</strong> — Notebook example · Section 74 · cell 150</summary>

<p>Decorator metadata classes retain functions and schema/input/output options. Here each metadata object is inspected and then exercised through a TypeAdapter.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 74</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>BeforeValidator</strong> — Notebook example · Section 74</summary>

<p>pydantic.BeforeValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.BeforeValidator</code></p>

</details>

<details>
<summary><strong>AfterValidator</strong> — Notebook example · Section 74</summary>

<p>pydantic.AfterValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.AfterValidator</code></p>

</details>

<details>
<summary><strong>PlainValidator</strong> — Notebook example · Section 74</summary>

<p>pydantic.PlainValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PlainValidator</code></p>

</details>

<details>
<summary><strong>WrapValidator</strong> — Notebook example · Section 74</summary>

<p>pydantic.WrapValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.WrapValidator</code></p>

</details>

<details>
<summary><strong>PlainSerializer</strong> — Notebook example · Section 74</summary>

<p>pydantic.PlainSerializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PlainSerializer</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Annotated metadata objects and encoders</strong> — Notebook example · Section 75 · cell 152</summary>

<p>Metadata attributes are constructor settings rather than functions; inspect them and verify representative validation/encoding operations.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 75</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>StringConstraints</strong> — Notebook example · Section 75</summary>

<p>pydantic.StringConstraints appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.StringConstraints</code></p>

</details>

<details>
<summary><strong>EncodedBytes</strong> — Notebook example · Section 75</summary>

<p>pydantic.EncodedBytes appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.EncodedBytes</code></p>

</details>

<details>
<summary><strong>EncodedStr</strong> — Notebook example · Section 75</summary>

<p>pydantic.EncodedStr appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.EncodedStr</code></p>

</details>

<details>
<summary><strong>Discriminator</strong> — Notebook example · Section 75</summary>

<p>pydantic.Discriminator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.Discriminator</code></p>

</details>

<details>
<summary><strong>decode</strong> — Notebook example · Section 75</summary>

<p>pydantic.EncodedBytes.decode appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.EncodedBytes.decode</code></p>

</details>

</details>

</details>

<details>
<summary><strong>URL constraint attributes and DSN hosts</strong> — Notebook example · Section 76 · cell 154</summary>

<p>URL constraints have a documented property for the non-default settings. Multi-host DSNs use a host list; single-host DSNs expose a hostname. No domain is contacted.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 76</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>UrlConstraints</strong> — Notebook example · Section 76</summary>

<p>pydantic.UrlConstraints appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.UrlConstraints</code></p>

</details>

<details>
<summary><strong>defined_constraints</strong> — Notebook example · Section 76</summary>

<p>pydantic.UrlConstraints.defined_constraints appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.UrlConstraints.defined_constraints</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Defaults and RootModel construction</strong> — Notebook example · Section 77 · cell 156</summary>

<p>A TypeAdapter exposes a default wrapper when its schema defines a default. RootModel.model_construct bypasses validation like BaseModel.model_construct.</p>

</details>

</details>

<details>
<summary><strong>Core validator and JSON schema reference</strong></summary>


<details>
<summary><strong>Core SchemaValidator methods and default wrappers</strong> — Fixture · Section 78 · cell 158</summary>

<p>Validate values in different input modes, inspect assignment behavior and the typed default wrapper. Use a local fixture BaseModel for assignment.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 78</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>SchemaValidator</strong> — Fixture · Section 78</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

<details>
<summary><strong>int_schema</strong> — Fixture · Section 78</summary>

<p>pydantic_core.core_schema.int_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.int_schema</code></p>

</details>

<details>
<summary><strong>with_default_schema</strong> — Fixture · Section 78</summary>

<p>pydantic_core.core_schema.with_default_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.with_default_schema</code></p>

</details>

<details>
<summary><strong>isinstance_python</strong> — Fixture · Section 78</summary>

<p>pydantic_core.SchemaValidator.isinstance_python appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator.isinstance_python</code></p>

</details>

<details>
<summary><strong>validate_strings</strong> — Fixture · Section 78</summary>

<p>pydantic_core.SchemaValidator.validate_strings appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator.validate_strings</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Structured error types, SchemaError, and error catalog</strong> — Notebook example · Section 79 · cell 160</summary>

<p>Errors have typed dictionaries, not just display text. Build a synthetic line error, inspect the available error metadata and catch an invalid schema definition.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 79</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>InitErrorDetails</strong> — Notebook example · Section 79</summary>

<p>pydantic_core.InitErrorDetails appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.InitErrorDetails</code></p>

</details>

<details>
<summary><strong>from_exception_data</strong> — Notebook example · Section 79</summary>

<p>pydantic_core.ValidationError.from_exception_data appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.ValidationError.from_exception_data</code></p>

</details>

<details>
<summary><strong>SchemaValidator</strong> — Notebook example · Section 79</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

<details>
<summary><strong>PydanticSerializationError</strong> — Notebook example · Section 79</summary>

<p>pydantic_core.PydanticSerializationError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.PydanticSerializationError</code></p>

</details>

<details>
<summary><strong>PydanticSerializationUnexpectedValue</strong> — Notebook example · Section 79</summary>

<p>pydantic_core.PydanticSerializationUnexpectedValue appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.PydanticSerializationUnexpectedValue</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Core URL builders and timezone methods</strong> — Notebook example · Section 80 · cell 162</summary>

<p>The low-level URL objects provide builders, query parsing and Unicode representation. TzInfo exposes timezone offset semantics; compare to known UTC-relative values.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 80</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>build</strong> — Notebook example · Section 80</summary>

<p>pydantic_core.Url.build appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.Url.build</code></p>

</details>

<details>
<summary><strong>pydantic_core.MultiHostUrl.build</strong> — Notebook example · Section 80</summary>

<p>pydantic_core.MultiHostUrl.build appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.MultiHostUrl.build</code></p>

</details>

<details>
<summary><strong>TzInfo</strong> — Notebook example · Section 80</summary>

<p>pydantic_core.TzInfo appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.TzInfo</code></p>

</details>

<details>
<summary><strong>utcoffset</strong> — Notebook example · Section 80</summary>

<p>pydantic_core.TzInfo.utcoffset appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.TzInfo.utcoffset</code></p>

</details>

<details>
<summary><strong>tzname</strong> — Notebook example · Section 80</summary>

<p>pydantic_core.TzInfo.tzname appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.TzInfo.tzname</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Experimental arguments schema</strong> — Notebook example · Section 81 · cell 164</summary>

<p>Pydantic has an experimental generator for callable argument schemas. This local example shows v3 arguments shape; it may change in a future version.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 81</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>SchemaValidator</strong> — Notebook example · Section 81</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

<details>
<summary><strong>validate_python</strong> — Notebook example · Section 81</summary>

<p>pydantic_core.SchemaValidator.validate_python appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator.validate_python</code></p>

</details>

<details>
<summary><strong>generate_arguments_schema</strong> — Notebook example · Section 81</summary>

<p>pydantic.experimental.arguments_schema.generate_arguments_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.experimental.arguments_schema.generate_arguments_schema</code></p>

</details>

</details>

</details>

<details>
<summary><strong>JSON Schema generator reference dispatch: trace actual methods</strong> — Fixture · Section 82 · cell 166</summary>

<p>GenerateJsonSchema dispatches from a core-schema dictionary to schema-generation methods. Instead of invoking internal methods in isolation, instrument public methods through genuine generation, and record only the methods actually reached. Each sample…</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 82</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>ConfigDict</strong> — Fixture · Section 82</summary>

<p>pydantic.ConfigDict appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.ConfigDict</code></p>

</details>

<details>
<summary><strong>Field</strong> — Fixture · Section 82</summary>

<p>pydantic.Field appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.Field</code></p>

</details>

<details>
<summary><strong>any_schema</strong> — Fixture · Section 82</summary>

<p>pydantic_core.core_schema.any_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.any_schema</code></p>

</details>

<details>
<summary><strong>generator_schema</strong> — Fixture · Section 82</summary>

<p>pydantic_core.core_schema.generator_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.generator_schema</code></p>

</details>

<details>
<summary><strong>chain_schema</strong> — Fixture · Section 82</summary>

<p>pydantic_core.core_schema.chain_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.chain_schema</code></p>

</details>

</details>

</details>

<details>
<summary><strong>GetCoreSchemaHandler and GetJsonSchemaHandler methods</strong> — Notebook example · Section 83 · cell 168</summary>

<p>The handler objects provide context to an advanced schema hook. Resolve a reference where available without mutating shared schema objects; generate_schema creates a schema independently of the current metadata.</p>

</details>

<details>
<summary><strong>SerializationInfo and ValidationInfo core metadata</strong> — Notebook example · Section 84 · cell 170</summary>

<p>Serialization context includes flags for include/exclude, alias mode and dump mode. Record the flags inside an actual serializer instead of constructing implementation proxy objects.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 84</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>ConfigDict</strong> — Notebook example · Section 84</summary>

<p>pydantic.ConfigDict appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.ConfigDict</code></p>

</details>

<details>
<summary><strong>field_validator</strong> — Notebook example · Section 84</summary>

<p>pydantic.field_validator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.field_validator</code></p>

</details>

<details>
<summary><strong>model_serializer</strong> — Notebook example · Section 84</summary>

<p>pydantic.model_serializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.model_serializer</code></p>

</details>

</details>

</details>

<details>
<summary><strong>CoreConfig typed settings</strong> — Fixture · Section 85 · cell 172</summary>

<p>CoreConfig is a low-level TypedDict passed to the underlying validator or serializer. Construct a genuine configuration and demonstrate selected coercion/JSON behavior. The remaining stored fields are shape fixtures, not independently tested policy…</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 85</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>CoreConfig</strong> — Fixture · Section 85</summary>

<p>pydantic_core.CoreConfig appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.CoreConfig</code></p>

</details>

<details>
<summary><strong>SchemaValidator</strong> — Fixture · Section 85</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

<details>
<summary><strong>str_schema</strong> — Fixture · Section 85</summary>

<p>pydantic_core.core_schema.str_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.str_schema</code></p>

</details>

<details>
<summary><strong>SchemaSerializer</strong> — Fixture · Section 85</summary>

<p>pydantic_core.SchemaSerializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaSerializer</code></p>

</details>

<details>
<summary><strong>bytes_schema</strong> — Fixture · Section 85</summary>

<p>pydantic_core.core_schema.bytes_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.bytes_schema</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Final core-schema structural gaps</strong> — Fixture · Section 86 · cell 174</summary>

<p>Some low-level schema declarations are sentinels or intentionally invalid. Use a real validation failure or a documented structural fixture rather than treating any schema dictionary as a working validator.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 86</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>missing_sentinel_schema</strong> — Fixture · Section 86</summary>

<p>pydantic_core.core_schema.missing_sentinel_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.missing_sentinel_schema</code></p>

</details>

<details>
<summary><strong>invalid_schema</strong> — Fixture · Section 86</summary>

<p>pydantic_core.core_schema.invalid_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.invalid_schema</code></p>

</details>

<details>
<summary><strong>is_subclass_schema</strong> — Fixture · Section 86</summary>

<p>pydantic_core.core_schema.is_subclass_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.is_subclass_schema</code></p>

</details>

<details>
<summary><strong>SchemaValidator</strong> — Fixture · Section 86</summary>

<p>pydantic_core.SchemaValidator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.SchemaValidator</code></p>

</details>

<details>
<summary><strong>to_string_ser_schema</strong> — Fixture · Section 86</summary>

<p>pydantic_core.core_schema.to_string_ser_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.to_string_ser_schema</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Deprecated core validator wrappers</strong> — Fixture · Section 87 · cell 176</summary>

<p>The old general_ and field_ wrapper names are compatibility helpers. Use with_info_* constructors in new code. Execute one local fixture for each older wrapper to verify migration behavior.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 87</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>general_before_validator_function</strong> — Fixture · Section 87</summary>

<p>pydantic_core.core_schema.general_before_validator_function appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.general_before_validator_function</code></p>

</details>

<details>
<summary><strong>general_after_validator_function</strong> — Fixture · Section 87</summary>

<p>pydantic_core.core_schema.general_after_validator_function appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.general_after_validator_function</code></p>

</details>

<details>
<summary><strong>general_plain_validator_function</strong> — Fixture · Section 87</summary>

<p>pydantic_core.core_schema.general_plain_validator_function appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.general_plain_validator_function</code></p>

</details>

<details>
<summary><strong>general_wrap_validator_function</strong> — Fixture · Section 87</summary>

<p>pydantic_core.core_schema.general_wrap_validator_function appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.general_wrap_validator_function</code></p>

</details>

<details>
<summary><strong>field_before_validator_function</strong> — Fixture · Section 87</summary>

<p>pydantic_core.core_schema.field_before_validator_function appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.field_before_validator_function</code></p>

</details>

</details>

</details>

<details>
<summary><strong>JSON schema references and warning categories</strong> — Notebook example · Section 88 · cell 178</summary>

<p>JSON schema reference aliases are string wrappers for static typing. Test generated multi-model definitions and warning emission with a local warning capture.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 88</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>GenerateJsonSchema</strong> — Notebook example · Section 88</summary>

<p>pydantic.json_schema.GenerateJsonSchema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.GenerateJsonSchema</code></p>

</details>

<details>
<summary><strong>generate_definitions</strong> — Notebook example · Section 88</summary>

<p>pydantic.json_schema.GenerateJsonSchema.generate_definitions appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.GenerateJsonSchema.generate_definitions</code></p>

</details>

<details>
<summary><strong>WithJsonSchema</strong> — Notebook example · Section 88</summary>

<p>pydantic.WithJsonSchema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.WithJsonSchema</code></p>

</details>

<details>
<summary><strong>emit_warning</strong> — Notebook example · Section 88</summary>

<p>pydantic.json_schema.GenerateJsonSchema.emit_warning appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.GenerateJsonSchema.emit_warning</code></p>

</details>

<details>
<summary><strong>Examples</strong> — Notebook example · Section 88</summary>

<p>pydantic.json_schema.Examples appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.Examples</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Warnings, helpers, capstone and extensions</strong></summary>


<details>
<summary><strong>Warnings and error metadata fixtures</strong> — Fixture · Section 89 · cell 180</summary>

<p>Warnings can be caught by a broader Pydantic warning class. Construct examples for the documented version-specific warning categories; they describe compatibility rather than new runtime validation behavior.</p>

</details>

<details>
<summary><strong>ConfigDict: serialization and documentation compatibility</strong> — Notebook example · Section 90 · cell 182</summary>

<p>Several settings affect representation rather than validation. json_encoders and ser_json_timedelta are compatibility settings in this release; prefer modern serializers and temporal configuration in new code.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 90</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>ConfigDict</strong> — Notebook example · Section 90</summary>

<p>pydantic.ConfigDict appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.ConfigDict</code></p>

</details>

<details>
<summary><strong>field_validator</strong> — Notebook example · Section 90</summary>

<p>pydantic.field_validator appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.field_validator</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Computed metadata, defaults and custom hooks</strong> — Notebook example · Section 91 · cell 184</summary>

<p>Computed field metadata can indicate deprecation, conditional exclusion and a custom title. Actual serializer output verifies conditional omission, not just stored flags.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 91</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>PrivateAttr</strong> — Notebook example · Section 91</summary>

<p>pydantic.PrivateAttr appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PrivateAttr</code></p>

</details>

<details>
<summary><strong>GetPydanticSchema</strong> — Notebook example · Section 91</summary>

<p>pydantic.GetPydanticSchema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.GetPydanticSchema</code></p>

</details>

<details>
<summary><strong>TypeAdapter</strong> — Notebook example · Section 91</summary>

<p>pydantic.TypeAdapter appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.TypeAdapter</code></p>

</details>

<details>
<summary><strong>default_factory_takes_validated_data</strong> — Notebook example · Section 91</summary>

<p>pydantic.PrivateAttr.default_factory_takes_validated_data appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PrivateAttr.default_factory_takes_validated_data</code></p>

</details>

<details>
<summary><strong>metadata_lookup</strong> — Notebook example · Section 91</summary>

<p>pydantic.fields.FieldInfo.metadata_lookup appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.fields.FieldInfo.metadata_lookup</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Exact payment syntax helper methods</strong> — Notebook example · Section 92 · cell 186</summary>

<p>For test purposes only, use the standard fictional card number already used earlier. These methods verify syntax, checksum and brand information; they perform no payment or account lookup.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 92</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>validate</strong> — Notebook example · Section 92</summary>

<p>pydantic.PaymentCardNumber.validate appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PaymentCardNumber.validate</code></p>

</details>

<details>
<summary><strong>validate_digits</strong> — Notebook example · Section 92</summary>

<p>pydantic.PaymentCardNumber.validate_digits appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PaymentCardNumber.validate_digits</code></p>

</details>

<details>
<summary><strong>validate_luhn_check_digit</strong> — Notebook example · Section 92</summary>

<p>pydantic.PaymentCardNumber.validate_luhn_check_digit appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PaymentCardNumber.validate_luhn_check_digit</code></p>

</details>

<details>
<summary><strong>validate_brand</strong> — Notebook example · Section 92</summary>

<p>pydantic.PaymentCardNumber.validate_brand appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PaymentCardNumber.validate_brand</code></p>

</details>

<details>
<summary><strong>strip_whitespace</strong> — Notebook example · Section 92</summary>

<p>pydantic.PaymentCardNumber.strip_whitespace appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.PaymentCardNumber.strip_whitespace</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Reference type aliases and validator callback contracts</strong> — Fixture · Section 93 · cell 188</summary>

<p>These typing aliases describe accepted callback or reference signatures, not runtime constructors. Bind functions to the published protocol annotations, invoke the original functions with safe fixtures, and inspect their type alias names. No static type…</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 93</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>SecretBytes</strong> — Fixture · Section 93</summary>

<p>pydantic.SecretBytes appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.SecretBytes</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Core custom error message methods</strong> — Notebook example · Section 94 · cell 190</summary>

<p>Render known and custom error strings on local synthetic values. Error text is secondary to stable structured codes.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 94</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>PydanticCustomError</strong> — Notebook example · Section 94</summary>

<p>pydantic_core.PydanticCustomError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.PydanticCustomError</code></p>

</details>

<details>
<summary><strong>PydanticKnownError</strong> — Notebook example · Section 94</summary>

<p>pydantic_core.PydanticKnownError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.PydanticKnownError</code></p>

</details>

<details>
<summary><strong>message</strong> — Notebook example · Section 94</summary>

<p>pydantic_core.PydanticCustomError.message appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.PydanticCustomError.message</code></p>

</details>

<details>
<summary><strong>pydantic_core.PydanticKnownError.message</strong> — Notebook example · Section 94</summary>

<p>pydantic_core.PydanticKnownError.message appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.PydanticKnownError.message</code></p>

</details>

</details>

</details>

<details>
<summary><strong>PostgresDsn host API compatibility</strong> — Notebook example · Section 95 · cell 192</summary>

<p>The installed public PostgresDsn.host accessor raises AttributeError for a multi-host URL; use documented hosts() for those values instead. This is an observed version-specific discrepancy, not a network error.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 95</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>TypeAdapter</strong> — Notebook example · Section 95</summary>

<p>pydantic.TypeAdapter appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.TypeAdapter</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Remaining JSON schema helper fixtures</strong> — Fixture · Section 96 · cell 194</summary>

<p>Some specialized generator methods expose older tuple forms, argument schema representation and serializer schema conversion. Their examples are intentionally small and version-bound.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 96</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>GenerateJsonSchema</strong> — Fixture · Section 96</summary>

<p>pydantic.json_schema.GenerateJsonSchema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.GenerateJsonSchema</code></p>

</details>

<details>
<summary><strong>call_schema</strong> — Fixture · Section 96</summary>

<p>pydantic_core.core_schema.call_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.call_schema</code></p>

</details>

<details>
<summary><strong>arguments_schema</strong> — Fixture · Section 96</summary>

<p>pydantic_core.core_schema.arguments_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.arguments_schema</code></p>

</details>

<details>
<summary><strong>resolve_ref_schema</strong> — Fixture · Section 96</summary>

<p>pydantic.json_schema.GenerateJsonSchema.resolve_ref_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.GenerateJsonSchema.resolve_ref_schema</code></p>

</details>

<details>
<summary><strong>ser_schema</strong> — Fixture · Section 96</summary>

<p>pydantic.json_schema.GenerateJsonSchema.ser_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.json_schema.GenerateJsonSchema.ser_schema</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Return validation configuration and typed-dict source class</strong> — Notebook example · Section 97 · cell 196</summary>

<p>Return validation can also be configured in validate_call. A core typed-dict schema may retain its source TypedDict class, not just field names.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 97</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>validate_call</strong> — Notebook example · Section 97</summary>

<p>pydantic.validate_call appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.validate_call</code></p>

</details>

<details>
<summary><strong>typed_dict_schema</strong> — Notebook example · Section 97</summary>

<p>pydantic_core.core_schema.typed_dict_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.typed_dict_schema</code></p>

</details>

<details>
<summary><strong>ConfigDict</strong> — Notebook example · Section 97</summary>

<p>pydantic.ConfigDict appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.ConfigDict</code></p>

</details>

<details>
<summary><strong>typed_dict_field</strong> — Notebook example · Section 97</summary>

<p>pydantic_core.core_schema.typed_dict_field appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.typed_dict_field</code></p>

</details>

<details>
<summary><strong>str_schema</strong> — Notebook example · Section 97</summary>

<p>pydantic_core.core_schema.str_schema appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic_core.core_schema.str_schema</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Capstone: validated data ingestion</strong> — Notebook example · Section 98 · cell 198</summary>

<p>Use a model and error ledger to process a small fictional batch. Preserve valid and rejected row counts instead of silently dropping errors. The resulting export is JSON compatible.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 98</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>ConfigDict</strong> — Notebook example · Section 98</summary>

<p>pydantic.ConfigDict appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.ConfigDict</code></p>

</details>

<details>
<summary><strong>Field</strong> — Notebook example · Section 98</summary>

<p>pydantic.Field appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>pydantic.Field</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Practice extensions</strong> — Fixture · Section Cell 200 · cell 200</summary>

<p>The reference at the exact release tag contains module-level directives as well as selected class/member lists. Our ledger expands module directives using public exports and class members available at runtime, plus explicit documented members. It is an…</p>

</details>

</details>

<details>
<summary><strong>Inventory and scope boundaries</strong></summary>


<details>
<summary><strong>Inventory summary</strong> — Gated · Section Cell 201 · cell 201</summary>

<p>36 pinned documentation files; 2998 inventoried object/member names. Counts include re-export aliases.</p>

</details>

</details>

</details>

## Reproducibility and scope

- Notebook SHA-256: `12833e0e91b7cf52d1a0287273665a8d194ac4b5957149015c95b3339d351326`
- Offline HTML SHA-256: `452cad61aa29e7646fc6b367265b4f3171b92c20a8d69e3e41d98d9e0e933770`
- Project validation: 18 deterministic CPU tests passed; no outbound connection permitted by tests.
- No repository-wide license is declared here. Existing package licenses are governed by their upstream terms; consult those terms separately.
- The notebook and map teach the pinned release. New library versions can change behavior.
