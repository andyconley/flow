# Changelog

All notable changes to flow are generated from Conventional Commits. Longer design context belongs in the documentation changed by the release.

### Highlights

- Managed updates can import an opted-in local private knowledge overlay without touching stock ownership or overwriting notes.
- Native Flow agents can opt in to local vector and hybrid knowledge search without enabling Ollama.


## [0.58.0](https://github.com/andyconley/flow/compare/v0.57.0...v0.58.0) (2026-11-30)

### Features

* **knowledge:** enable local vector retrieval for native agents ([66ad455](https://github.com/andyconley/flow/commit/66ad455ab9eb88d7dd62737463ee287a6524f0eb))
* **knowledge:** sync opted-in private cards during Flow update ([1d23a9a](https://github.com/andyconley/flow/commit/1d23a9a6510516373acb152d58eff100683bccdd))

### Bug Fixes

* **knowledge:** preserve native installer result contract ([3fca81a](https://github.com/andyconley/flow/commit/3fca81a0cb985b719ee27739bcc0dc7fcd7dddb9))
* **knowledge:** trim optional enrichment targets to fit the batch budget ([68018b1](https://github.com/andyconley/flow/commit/68018b11740ab9ee4ad5de982c28260e7b06d00e))

## [0.57.0](https://github.com/andyconley/flow/compare/v0.56.2...v0.57.0) (2026-11-28)

### Features

* **v2:** use native SDK specialists and add host-native reviews ([5cfd01f](https://github.com/andyconley/flow/commit/5cfd01fccd4c2444974aca93f1e82e530a393070))

### Tests

* **v2:** expect uncapped bundled role recipes ([b6fb804](https://github.com/andyconley/flow/commit/b6fb80464f21d589c157e85ddf388b1933bcd355))

## [0.56.2](https://github.com/andyconley/flow/compare/v0.56.1...v0.56.2) (2026-11-10)

### Bug Fixes

* **v2:** keep delegated recipes valid for emoji and large project context ([#157](https://github.com/andyconley/flow/issues/157)) ([e544505](https://github.com/andyconley/flow/commit/e544505f7ac1462758d9d6c5b91edc9463e01184))

## [0.56.1](https://github.com/andyconley/flow/compare/v0.56.0...v0.56.1) (2026-11-03)

### Bug Fixes

* preserve operation history and failed attempt evidence ([#156](https://github.com/andyconley/flow/issues/156)) ([d03f508](https://github.com/andyconley/flow/commit/d03f508fc6977216040741d08a4f6e92784608a2))

## [0.56.0](https://github.com/andyconley/flow/compare/v0.55.1...v0.56.0) (2026-11-03)

### Features

* add read-only work review and attempt evidence ([#155](https://github.com/andyconley/flow/issues/155)) ([ce3725c](https://github.com/andyconley/flow/commit/ce3725cc9e0b47fc9715b7b300be03261c05a427))

### Highlights

- Patch body-parser and fast-uri in the native adapter dependency tree without upgrading the pinned SDKs.


## [0.55.1](https://github.com/andyconley/flow/compare/v0.55.0...v0.55.1) (2026-11-01)

### Bug Fixes

* patch native adapter runtime dependencies ([#154](https://github.com/andyconley/flow/issues/154)) ([378b90b](https://github.com/andyconley/flow/commit/378b90b55734eabb70ae5dc44d41a4a6ea67279c))

### Highlights

- Constrain Flow to Codex and Claude subscriptions while retaining knowledge ingestion and text search without Ollama.


## [0.55.0](https://github.com/andyconley/flow/compare/v0.54.3...v0.55.0) (2026-11-01)

### Features

* constrain workers and knowledge to native subscriptions ([#152](https://github.com/andyconley/flow/issues/152)) ([9bf52f3](https://github.com/andyconley/flow/commit/9bf52f3b24eba46b9dfa099aee81c07d20e69d1c))

### Bug Fixes

* reconcile native searches and recover interrupted caches ([#153](https://github.com/andyconley/flow/issues/153)) ([6969407](https://github.com/andyconley/flow/commit/696940798e2108534a9d38c29553f08136349ca5))

## [0.54.3](https://github.com/andyconley/flow/compare/v0.54.2...v0.54.3) (2026-10-25)

### Bug Fixes

* require initial specialist expertise search ([#151](https://github.com/andyconley/flow/issues/151)) ([2080bcf](https://github.com/andyconley/flow/commit/2080bcf5f56d49ae30540415ad774a35c3875cbe)), closes [#150](https://github.com/andyconley/flow/issues/150)

## [0.54.2](https://github.com/andyconley/flow/compare/v0.54.1...v0.54.2) (2026-10-22)

### Bug Fixes

* recover invalid research handoffs and retain verification evidence ([#149](https://github.com/andyconley/flow/issues/149)) ([b578b09](https://github.com/andyconley/flow/commit/b578b09232e43a95c7d3fb4362e3cd434638b30d))

### Maintenance

* **ci:** add main-only gated release recovery dispatch ([#148](https://github.com/andyconley/flow/issues/148)) ([ddf4716](https://github.com/andyconley/flow/commit/ddf4716e38887092d1175c824b50cb6b51791464))

### Highlights

- Show the selected Flow release, source and mode clearly while preserving legacy recovery state and keeping installer JSON output clean.


## [0.54.1](https://github.com/andyconley/flow/compare/v0.54.0...v0.54.1) (2026-10-22)

### Bug Fixes

* clarify selected release and retained legacy installer state ([#147](https://github.com/andyconley/flow/issues/147)) ([8ed2f86](https://github.com/andyconley/flow/commit/8ed2f86b97f110eb7ed8ef814619cccf4d4c93f4))

### Highlights

- Goose can choose approved Codex, Claude and local Ollama workers with immutable dispatch, independent private review and provider-matched authentication readiness.


## [0.54.0](https://github.com/andyconley/flow/compare/v0.53.0...v0.54.0) (2026-10-22)

### Features

* let Goose select approved native and local workers ([#146](https://github.com/andyconley/flow/issues/146)) ([1299757](https://github.com/andyconley/flow/commit/1299757e9018f6fe21f931307df6a52bdf6c6e60))

### Highlights

- Explicit worker profiles and open-ended local output. Qualification used a deterministic coordinator; private Claude ACP needs sign-in. Publishing does not activate installs or model defaults.


## [0.53.0](https://github.com/andyconley/flow/compare/v0.52.2...v0.53.0) (2026-10-21)

### Features

* select frozen local implementation worker profiles ([#145](https://github.com/andyconley/flow/issues/145)) ([94fa8d7](https://github.com/andyconley/flow/commit/94fa8d710b53f8b097102990ba1cf7efd289166f))

### Highlights

- Fix piped-installer consent, separate local model download approval, report activation clearly, and reject extraction-model drift. Prompt and small-wheel transfer verified; full fresh acquisition remains untested.
- Fix piped-installer prompts and add separate local model download consent with size/digest checks. Install/update reports the active version. Prompt/small-wheel transfer verified; full fresh acquisition remains untested.


## [0.52.2](https://github.com/andyconley/flow/compare/v0.52.1...v0.52.2) (2026-10-20)

### Bug Fixes

* preserve approved extraction model identity through provisioning ([eabf669](https://github.com/andyconley/flow/commit/eabf66944640bae7ef450557b8fa2bc223fef6b9))
* repair installer consent and explicit local model setup ([c9fc4ab](https://github.com/andyconley/flow/commit/c9fc4ab75813e243cce371f8c61951dcaab3e1e1))

### Highlights

- Candidate-bound recover-review adds fresh checks/review with explicit approval and budget, never implementation. Pauses preserve remaining time; preflight blocks unready providers. Live MacBook qualification remains pending.
- Install/update asks before acquiring missing knowledge assets and audits a snapshot before activation; explicit offline/defer modes preserve control. v0.52.0 needs corrected bootstrap once; full fresh acquisition remains untested.


## [0.52.1](https://github.com/andyconley/flow/compare/v0.52.0...v0.52.1) (2026-10-20)

### Bug Fixes

* provision knowledge during normal install and update ([83174d9](https://github.com/andyconley/flow/commit/83174d9344fa90f31da87833f2c8c63f0ae63bec))
* **v2:** preserve pause budgets and candidate review recovery ([7df514c](https://github.com/andyconley/flow/commit/7df514c112ac974e628e85ead888c5009722255b))

### Highlights

- Opt-in setup --download; 21 cards/6 roles. Managed edits autoindex; external edits catch up next use or optional watcher. Qualified: readonly local gpt-oss:20b ACP only; full fresh acquisition untested. See knowledge/README.md.


## [0.52.0](https://github.com/andyconley/flow/compare/v0.51.2...v0.52.0) (2026-10-20)

### Features

* add durable local knowledge and managed retrieval ([3249b5a](https://github.com/andyconley/flow/commit/3249b5a7044ccc14c2347a44845c197dff97496c))

### Bug Fixes

* preserve agent providers during knowledge-enabled launches ([839b769](https://github.com/andyconley/flow/commit/839b76953e0a28234e825ea729e3efacdf469116))

## [0.51.2](https://github.com/andyconley/flow/compare/v0.51.1...v0.51.2) (2026-10-20)

### Bug Fixes

* accept HTTP whitespace around quota header numbers ([20b10c9](https://github.com/andyconley/flow/commit/20b10c99df2558ae33177a63c08ad6e8b33fac2c))
* handle secondary quota responses without retry headers ([48befe2](https://github.com/andyconley/flow/commit/48befe2b950ad25558b6367c995f3250cdae64ae))
* honor GitHub quota resets and preserve safe diagnostics ([659b265](https://github.com/andyconley/flow/commit/659b265f09a9c650934d6e6593bacda7d565d2f4))

## [0.51.1](https://github.com/andyconley/flow/compare/v0.51.0...v0.51.1) (2026-10-20)

### Bug Fixes

* explain Node and npm prerequisites before installation ([9bf6ccc](https://github.com/andyconley/flow/commit/9bf6ccca49c3a5deef04f3ac7041f75f76f6394b))
* retain prerequisite context for unreadable version output ([abf7ae4](https://github.com/andyconley/flow/commit/abf7ae4ef42a6db7940b38829bbbdecd642eb845))

## [0.51.0](https://github.com/andyconley/flow/compare/v0.50.1...v0.51.0) (2026-10-20)

### ⚠ BREAKING CHANGES

* Normal installation and updates select managed Flow v2 on Apple Silicon macOS 15+ with Python 3.12 and Node 24. Legacy installations require the one-time release bootstrap; OpenHands execution is retired.

### Features

* ship v2-only managed releases and stage coordination ([007e013](https://github.com/andyconley/flow/commit/007e0131f8f11f39bd5a9392872f6aee7958f977))

### Bug Fixes

* bind public release verification to the tested build manifest ([8c3c7a0](https://github.com/andyconley/flow/commit/8c3c7a0805c919c415325fdd69a2860d227140f5))
* capture bounded private ACP tool evidence ([cb9faf8](https://github.com/andyconley/flow/commit/cb9faf8c509b86cf2f9b2b340bdbf3844c76ce97))
* enable portable read-only SQLite URI connections ([a04cc61](https://github.com/andyconley/flow/commit/a04cc6138f76d8cb10440871126b3d8698ec4f32))
* reject retired releases in the managed bootstrap ([962a530](https://github.com/andyconley/flow/commit/962a53091193ebce30886230aa7dd7f5297e959a))
* repair v2 native worker execution and completion ([57e61c9](https://github.com/andyconley/flow/commit/57e61c960bf2f559538b31270a42b120677443a8))
* repair v2 worker scratch scope and delegation defaults ([1c98a09](https://github.com/andyconley/flow/commit/1c98a093b066fd121e6acd04258a3d9f1335053d))

### Continuous Integration

* avoid duplicate production Goose builds on main ([4f9af8a](https://github.com/andyconley/flow/commit/4f9af8a68134273ade01fa83601a2e1d9e640b7b))

## [0.50.1](https://github.com/andyconley/flow/compare/v0.50.0...v0.50.1) (2026-10-19)

### Bug Fixes

* validate bundled Goose during prepare dry runs ([745fbfc](https://github.com/andyconley/flow/commit/745fbfcc3dbbd3c4dc2ff5c16394b560772dee59))

## [0.50.0](https://github.com/andyconley/flow/compare/v0.49.1...v0.50.0) (2026-10-19)

### Features

* bundle verified Goose build for Apple Silicon ([35a3cf1](https://github.com/andyconley/flow/commit/35a3cf1ddc44659ef3f6b529643e47ce23ffd19b))

### Bug Fixes

* automatically provision bundled Goose during v2 install ([f50c9cc](https://github.com/andyconley/flow/commit/f50c9ccfff5e317ebac0e1351c7bf065f765b29a))

## [0.49.1](https://github.com/andyconley/flow/compare/v0.49.0...v0.49.1) (2026-10-19)

### Bug Fixes

* **flow-v2:** retain guidance after rejected checkpoint creation ([6883ee0](https://github.com/andyconley/flow/commit/6883ee03a32d01cfaadeac4b49f81dd8d9e3855c))

## [0.49.0](https://github.com/andyconley/flow/compare/v0.48.0...v0.49.0) (2026-10-18)

### Features

* **flow-v2:** restore observability and legacy work discovery ([26dbf03](https://github.com/andyconley/flow/commit/26dbf0388f30f75e1de30dabdac7036b5108435b))

### Tests

* **flow-v2:** preserve evidence and role rendering regressions ([1af73fd](https://github.com/andyconley/flow/commit/1af73fd05cddbd9c0795495682956a755f44148c))
* **flow-v2:** retain adapter source guard regression ([cf62073](https://github.com/andyconley/flow/commit/cf6207312138df383266c0f80de76b3a4236b642))
* **runtime:** isolate sandbox and deadline fixtures from host setup ([44ef294](https://github.com/andyconley/flow/commit/44ef2944a7df70c47b8dd06f3ae61809a3486e39))

## [0.48.0](https://github.com/andyconley/flow/compare/v0.47.0...v0.48.0) (2026-10-18)

### Features

* **flow-v2:** add Goose LangGraph preview and reversible installer ([2b0b29d](https://github.com/andyconley/flow/commit/2b0b29d22e7a4824794ff4588c2230e9194b0020))

### Bug Fixes

* **runtime:** pin compatible LiteLLM for OpenHands transport ([5cd21cf](https://github.com/andyconley/flow/commit/5cd21cf9f6413f8425fe792ff5f040c931845466))

### Documentation

* **flow-v2:** lead with reproducible source preparation ([a234083](https://github.com/andyconley/flow/commit/a23408370b9023d5b70f2b94504b7770cec4f99d))

## [0.47.0](https://github.com/andyconley/flow/compare/v0.46.1...v0.47.0) (2026-10-17)

### ⚠ BREAKING CHANGES

* **runtime:** install and update adopt incoming behavior defaults without
prompting; implementation delegation uses provider-qualified targets and
automatic permission handling is the default.

### Features

* **runtime:** adopt install defaults and delegate across providers ([10dbe6b](https://github.com/andyconley/flow/commit/10dbe6b89d8989b3ff0336bdd364fc284193766b))

## [0.46.1](https://github.com/andyconley/flow/compare/v0.46.0...v0.46.1) (2026-10-16)

### Bug Fixes

* bound coordinator skill context and persist checked task actions ([c6f888b](https://github.com/andyconley/flow/commit/c6f888b93b65c48e4632a3a0574df67cc69da370))
* validate lazy runtime modules during release staging ([19fc9e4](https://github.com/andyconley/flow/commit/19fc9e4a51eb130baa0fce4d995e00cdcfc9eeb3))

## [0.46.0](https://github.com/andyconley/flow/compare/v0.45.1...v0.46.0) (2026-10-16)

### Features

* prefer eligible local workers with mixed hosted fallback ([8c4e434](https://github.com/andyconley/flow/commit/8c4e434969afadb57f1813e6e053374cdcf0c171))
* route implementation through an OpenHands policy coordinator ([e2de27f](https://github.com/andyconley/flow/commit/e2de27f8a5651f5a0d36b928b7762c61ca298773))

### Bug Fixes

* align shaping validation with native role dispatch ([9a2f78e](https://github.com/andyconley/flow/commit/9a2f78e53a64c250f2bbb15ec91d190d0666440b))
* forward configured Ollama context to native requests ([5ac5735](https://github.com/andyconley/flow/commit/5ac57352b50f343d29a6d8061e7ebd81e0352940))
* honor explicit unverified Ollama enablement ([654f223](https://github.com/andyconley/flow/commit/654f223f0cb19e3a916856ce909bca15748929c7))
* restore local SDK implementation coordinator default ([ac8b666](https://github.com/andyconley/flow/commit/ac8b666191d42cb16cb5bdbf4ed56bd9c4b13891))

### Documentation

* clarify local coordinator and implementation dispatch boundaries ([5a8e8b2](https://github.com/andyconley/flow/commit/5a8e8b2eae2ffabebd0989980a1d606312365b26))

## [0.45.1](https://github.com/andyconley/flow/compare/v0.45.0...v0.45.1) (2026-10-15)

### Bug Fixes

* **release:** validate the native permission proxy in staged installs ([aa09f1c](https://github.com/andyconley/flow/commit/aa09f1ca6760957470cda928612b38b6fc2640f2))
* **runtime:** require human terminal decisions for native ACP permissions ([0f95ce7](https://github.com/andyconley/flow/commit/0f95ce797a3d175ee5a0d298234660eabcba95ea))
* **runtime:** wire native profiles and expose resolved agent configuration ([6ede7ac](https://github.com/andyconley/flow/commit/6ede7ac375738c39a72265994ad656460bcc8877))

### Tests

* **runtime:** gate interactive native child wiring in CI ([72ba8f5](https://github.com/andyconley/flow/commit/72ba8f54707396120e2ec29f6cc49352ca7638c8))

### Highlights

- Workflow handoffs now require current verification evidence, protect approved criteria, and bound incomplete-review repairs across sessions.


## [0.45.0](https://github.com/andyconley/flow/compare/v0.44.4...v0.45.0) (2026-10-15)

### Features

* **workflow:** bind handoffs to verified evidence and bounded review repairs ([bebff68](https://github.com/andyconley/flow/commit/bebff683702aab312fa19577e75a41325d30e03c))

### Tests

* **workflow:** bind recovery faults to the executing module ([f4ee745](https://github.com/andyconley/flow/commit/f4ee74534cd3d263c8a42b9e48b546426af44725))

### Highlights

- Shaper and Delivery Lead hosts can delegate to all 13 Codex specialists through explicit role-file registrations that preserve user settings and existing model choices.


## [0.44.4](https://github.com/andyconley/flow/compare/v0.44.3...v0.44.4) (2026-10-13)

### Bug Fixes

* explicitly register generated Codex specialist roles ([58eabc0](https://github.com/andyconley/flow/commit/58eabc00f763fbcc8624dfa173d524e9660e5183))
* keep unchanged Codex ownership receipts intact ([22897f1](https://github.com/andyconley/flow/commit/22897f13c99d9a86c3026afcdf5a6b1d8c068bcc))
* persist role ownership before registration and validate copy fallback ([0800bce](https://github.com/andyconley/flow/commit/0800bce6b9f06cc2535f4175f27d0b73ff99ba71))
* preserve symlinked Codex ownership receipts ([da6ad5c](https://github.com/andyconley/flow/commit/da6ad5c2f3f99923798e0071c919dbf2d4cc25c6))
* preserve Unicode in Codex role registrations ([3b35ed2](https://github.com/andyconley/flow/commit/3b35ed2e45faa240f35338d22d1ee7f39d0146ef))
* reject path separators in Codex role registrations ([d9a3e43](https://github.com/andyconley/flow/commit/d9a3e4364b5db5bc9e9d039f08e64b6febc6464d))
* reject reserved Codex settings as role names ([19f3c3d](https://github.com/andyconley/flow/commit/19f3c3d8005ddd32b0a17036d5d11a7f84fd0271))
* reserve legacy Codex agent job setting ([b62bb62](https://github.com/andyconley/flow/commit/b62bb6256a2e6deb88888565ad1f9a85dab9cbaa))
* restore generated outputs when Codex receipt persistence fails ([5a38ddc](https://github.com/andyconley/flow/commit/5a38ddc681c917ecf57f78a423994d58f2846caf))
* restore only changed files after receipt failure ([3abbbd2](https://github.com/andyconley/flow/commit/3abbbd2bf6aa91529415f4254f08db2ab6cc1558))

### Documentation

* clarify Codex registration write order ([446136e](https://github.com/andyconley/flow/commit/446136ef76466bf8ce196420a5b0b13d9479ca44))

### Tests

* cover registration module in release staging guard ([e688696](https://github.com/andyconley/flow/commit/e688696b63d7258ec671b5a814ab929c3d25ca08))
* isolate role registration recovery fixtures ([cc8bb1e](https://github.com/andyconley/flow/commit/cc8bb1e516c27b6470e4986a33e1a52c64ef714a))

### Highlights

- Native planning handoffs keep the host as Delivery Lead and reference specialist roles for separate delegation without embedding conflicting persona instructions.
- Planning now supports an approved definition without a solution stage and keeps Delivery Lead ownership on the host-facing instructions.


## [0.44.3](https://github.com/andyconley/flow/compare/v0.44.2...v0.44.3) (2026-10-12)

### Bug Fixes

* keep specialist personas out of native planning handoffs ([12b99c6](https://github.com/andyconley/flow/commit/12b99c696795a41f7d17ae111f9c4beea141bfda))
* prefer the approved solution as planning basis ([7a8b753](https://github.com/andyconley/flow/commit/7a8b753b0a4994addee04113a461037e54dc4e8f))
* separate planning host ownership from specialist work ([926538b](https://github.com/andyconley/flow/commit/926538bd6dcf2dc8da9772d64544af9a90dd4799))

### Highlights

- After solution approval, the host coordinates planning and validation as Delivery Lead and requests explicit plan approval before implementation.


## [0.44.2](https://github.com/andyconley/flow/compare/v0.44.1...v0.44.2) (2026-10-12)

### Bug Fixes

* make host Delivery Lead planning coordination explicit ([b01aa1e](https://github.com/andyconley/flow/commit/b01aa1ef56f8fb0e035b7817816a0282c80b7d71))

### Highlights

- OpenHands usage now joins native reports without duplicate counts, survives parent restarts and interruptions, and archived workflows regain searchable enrichment.


## [0.44.1](https://github.com/andyconley/flow/compare/v0.44.0...v0.44.1) (2026-10-12)

### Bug Fixes

* preserve outcomes when SDK metrics are unavailable ([8779eb4](https://github.com/andyconley/flow/commit/8779eb4d83cadfa7f6e2a21d9b02438f1b4b1aed))
* require SDK reporting helpers in release staging ([376c001](https://github.com/andyconley/flow/commit/376c001f09a8cb2e8181b187a4eae501d7f754a4))
* restore OpenHands usage reporting and archive enrichment ([ed83e29](https://github.com/andyconley/flow/commit/ed83e29938a72fe47c81d906c00c546d8f425933))

### Tests

* isolate archive preflight and exercise reporting CLI ([d9b726d](https://github.com/andyconley/flow/commit/d9b726d0accfd93443f8746debc7fbd7a133e974))
* keep archive project separate from machine home ([5671f37](https://github.com/andyconley/flow/commit/5671f374064dc70465fc3b431695f96d7854c72d))

### Highlights

- Coordinate custom local, Claude and Codex specialists with stock OpenHands delegation and optional local model routing.


## [0.44.0](https://github.com/andyconley/flow/compare/v0.43.0...v0.44.0) (2026-10-12)

### Features

* **runtime:** reuse stock model routing and native specialist delegation ([6834b8d](https://github.com/andyconley/flow/commit/6834b8dca2ae932ba6072a038f511746dc4abcfd))

### Bug Fixes

* **runtime:** preserve nested skill package boundaries in specialist context ([12ea943](https://github.com/andyconley/flow/commit/12ea943e5d50e9fcdf4cd853438599d0df98bf83))
* **runtime:** preserve routing headroom and reject invalid explicit bindings ([faeea8d](https://github.com/andyconley/flow/commit/faeea8df21c7782bec5410e9623935cedd8c6ac6))
* **runtime:** retain routed profiles across fresh process continuation ([b5e27d6](https://github.com/andyconley/flow/commit/b5e27d6411422178a2350f390e9067585602e482))
* **runtime:** surface SDK remote factory serialization limits ([f120d4a](https://github.com/andyconley/flow/commit/f120d4ac66cbd3974c7e3f0ac9148c982ed54041))

### Tests

* **runtime:** record native Claude acceptance and retain remote project discovery ([175b59c](https://github.com/andyconley/flow/commit/175b59c130ec8e9ff213f6a8fa5123c16441a910))

## [0.43.0](https://github.com/andyconley/flow/compare/v0.42.1...v0.43.0) (2026-10-11)

### Features

* distribute Flow roles to native agents and OpenHands delegation ([2d132c2](https://github.com/andyconley/flow/commit/2d132c2e4c578c30f2e969c2045f80ab9f72ee3d))

### Bug Fixes

* **ci:** verify releases with pinned OpenHands and all agent surfaces ([028ff11](https://github.com/andyconley/flow/commit/028ff11088da8b848a5f0cc32815ede12ed90717))
* **cli:** reject invalid update flags before activation ([8aae512](https://github.com/andyconley/flow/commit/8aae512bb532621e12c54024a82ee21aa7cebd6c))
* **install:** activate stock OpenHands after predecessor upgrades ([57afb05](https://github.com/andyconley/flow/commit/57afb05758b6c1f9d9e8fb684b28d6156e0d2245))
* **runtime:** revalidate activation and retain archive digest history ([6fd1ae7](https://github.com/andyconley/flow/commit/6fd1ae76bf182fa3292a2819a6110119f7de617a))
* **workflow:** keep inspection free of runtime activation ([50ad7a7](https://github.com/andyconley/flow/commit/50ad7a7cbf8d448e64561bc820c2d229d4d252fb))

### Tests

* **install:** preserve virtualenv context in Python selection fixture ([0421311](https://github.com/andyconley/flow/commit/04213115c4d0209c99d5fc9bf303504879e454ef))
* replace retired MAF provisioning in runtime smoke coverage ([911c56d](https://github.com/andyconley/flow/commit/911c56dc41625b2bf9bc1e7104fc739b004ee670))
* validate complete generated roster with pinned OpenHands CI ([7d1d35b](https://github.com/andyconley/flow/commit/7d1d35ba72997cc5cdcf793737768d95422b8797))

### Highlights

- Preserve shared mixed-provider call limits and review approved edited source, including large edits and native test commands.


## [0.42.1](https://github.com/andyconley/flow/compare/v0.42.0...v0.42.1) (2026-10-08)

### Bug Fixes

* preserve retained mixed execution authority ([aa6f4b5](https://github.com/andyconley/flow/commit/aa6f4b576e410767162d8d91783f83dd5f52d7c7))

### Highlights

- Configure machine-local inference context separately from approved runtime budgets, with retained local sessions and source-bound verification.


## [0.42.0](https://github.com/andyconley/flow/compare/v0.41.1...v0.42.0) (2026-10-08)

### Features

* configure runtime budgets and machine-local inference profiles ([9ea08a1](https://github.com/andyconley/flow/commit/9ea08a1a43db463774b66543b62900695a785fcc))

## [0.41.1](https://github.com/andyconley/flow/compare/v0.41.0...v0.41.1) (2026-10-07)

### Bug Fixes

* **release:** authenticate read-only publication verification ([ad8d81f](https://github.com/andyconley/flow/commit/ad8d81fb232c569333f468db6a1056bdd6d4220d))

## [0.41.0](https://github.com/andyconley/flow/compare/v0.40.16...v0.41.0) (2026-10-07)

### Features

* **local-agents:** adopt retained native POC runtime ([98d5419](https://github.com/andyconley/flow/commit/98d5419b4c49a72d2efd54f677169acdb516d4e4))

### Bug Fixes

* **local-agents:** honor frame allowance and serialized handoffs ([7b94435](https://github.com/andyconley/flow/commit/7b944350652d5a187d2efb7412caa668f854a7cf))
* **release:** verify pinned legacy bootstrap upgrade recovery ([208e05e](https://github.com/andyconley/flow/commit/208e05e616a6472170daf487029fdfc8d59c8731))

### Code Refactoring

* **ledger:** check v9 budgets before reserving sends ([12f0ebe](https://github.com/andyconley/flow/commit/12f0ebe86dc207c57243ab9af4ae6ab87e79226d))
* **ledger:** exclude no-send closures from budget slots ([e21f014](https://github.com/andyconley/flow/commit/e21f014600fe395387a0ee78e6d6587e7a622ad7))
* **maf:** restore stock Magentic delivery coordination ([276f340](https://github.com/andyconley/flow/commit/276f340e24163a72cff3b630308a0cb8ecd51caf))

### Tests

* **local-agents:** use portable approved fixture interpreter ([c9b0143](https://github.com/andyconley/flow/commit/c9b0143743d34ed4b731290649f3eeaf821ddcce))

## [0.40.16](https://github.com/andyconley/flow/compare/v0.40.15...v0.40.16) (2026-10-02)

### Bug Fixes

* bind v9 receipt outputs during handoff ([86087eb](https://github.com/andyconley/flow/commit/86087ebdb5d6d5fe958703c47f40d6ac82575038))

## [0.40.15](https://github.com/andyconley/flow/compare/v0.40.14...v0.40.15) (2026-10-02)

### Bug Fixes

* seal exhausted v9 pre-send refusals ([897b652](https://github.com/andyconley/flow/commit/897b6522ed149fa4626e17efff1eadc563dcc305))

### Tests

* classify v9 terminal closure write ([63da493](https://github.com/andyconley/flow/commit/63da4931768d50384a012fc60be42e5a90cd3841))

## [0.40.14](https://github.com/andyconley/flow/compare/v0.40.13...v0.40.14) (2026-10-02)

### Bug Fixes

* resume persisted v9 refusal chains ([e42574a](https://github.com/andyconley/flow/commit/e42574a418089e43e4776a6f76a5e5ffb4d147ca))

## [0.40.13](https://github.com/andyconley/flow/compare/v0.40.12...v0.40.13) (2026-10-02)

### Bug Fixes

* remove Ollama execution deadlines ([15d1aa2](https://github.com/andyconley/flow/commit/15d1aa228554420fa8e983ef26d590c3ad357294))
* stabilize release dates across midnight ([0e4dd12](https://github.com/andyconley/flow/commit/0e4dd128acc31b1e173c2b48b6316736cea6d0db))

## [0.40.12](https://github.com/andyconley/flow/compare/v0.40.11...v0.40.12) (2026-10-02)

### Bug Fixes

* continue verifier fallback after no-send refusal ([f067f39](https://github.com/andyconley/flow/commit/f067f39e406c37a63bfde2ce3440c15993fe7a2c))

## [0.40.11](https://github.com/andyconley/flow/compare/v0.40.10...v0.40.11) (2026-10-02)

### Bug Fixes

* register v9 resume command help ([2b2d61d](https://github.com/andyconley/flow/commit/2b2d61dd054837a2f4400eefa58bba4fb097458d))
* resume clean v9 delivery boundaries ([8dc145d](https://github.com/andyconley/flow/commit/8dc145d9a07964d63c98c131be05a430b0b28057))

## [0.40.10](https://github.com/andyconley/flow/compare/v0.40.9...v0.40.10) (2026-10-02)

### Bug Fixes

* honor verifier input budgets ([afa9f16](https://github.com/andyconley/flow/commit/afa9f16a10ec0d6238ebc49ca2a0be61efadd9e1))

## [0.40.9](https://github.com/andyconley/flow/compare/v0.40.8...v0.40.9) (2026-10-02)

### Bug Fixes

* preserve hosted staging merge base ([e58bf06](https://github.com/andyconley/flow/commit/e58bf068d4cfb168e2936f678a3936f7c3d478bc))

## [0.40.8](https://github.com/andyconley/flow/compare/v0.40.7...v0.40.8) (2026-10-02)

### Bug Fixes

* preserve failed repair turn diffs ([ac3b8e9](https://github.com/andyconley/flow/commit/ac3b8e96c205ff2d27447edcd8c7414d4c941098))

## [0.40.7](https://github.com/andyconley/flow/compare/v0.40.6...v0.40.7) (2026-10-02)

### Bug Fixes

* retry recoverable chartered test failures ([2bb4229](https://github.com/andyconley/flow/commit/2bb4229ad7b941cece575345206ae43cc5f1d8c6))

## [0.40.6](https://github.com/andyconley/flow/compare/v0.40.5...v0.40.6) (2026-10-02)

### Bug Fixes

* preserve hosted regression baselines ([0ca3dab](https://github.com/andyconley/flow/commit/0ca3dab1a14708063d61be2eab671aeea4e9db08))

## [0.40.5](https://github.com/andyconley/flow/compare/v0.40.4...v0.40.5) (2026-10-02)

### Bug Fixes

* align v9 maf and provider deadlines ([e5d714f](https://github.com/andyconley/flow/commit/e5d714f6964db7cfd33e79a4c47fd47e61905e60))
* support approved v9 charter successors ([1cdf601](https://github.com/andyconley/flow/commit/1cdf6015c870c09d57a8edd7914c84d8a3c43319))

## [0.40.4](https://github.com/andyconley/flow/compare/v0.40.3...v0.40.4) (2026-10-02)

### Bug Fixes

* bound v9 provider timeouts by operation ([7d1d68c](https://github.com/andyconley/flow/commit/7d1d68c2589bfaad860635e528a1bf8d3d232333))

## [0.40.3](https://github.com/andyconley/flow/compare/v0.40.2...v0.40.3) (2026-10-02)

### Bug Fixes

* avoid nested codex sandbox failure ([aedbe3e](https://github.com/andyconley/flow/commit/aedbe3e80bc7883533ab3c92fd37b0fa84ee982f))

## [0.40.2](https://github.com/andyconley/flow/compare/v0.40.1...v0.40.2) (2026-10-02)

### Bug Fixes

* seal invalid hosted edit results ([39bf7fc](https://github.com/andyconley/flow/commit/39bf7fc45b73f49b4944e5a1bffa1ac6e39a0d41))

## [0.40.1](https://github.com/andyconley/flow/compare/v0.40.0...v0.40.1) (2026-10-02)

### Bug Fixes

* recover from provider capacity and migrate v9 charters ([18f588b](https://github.com/andyconley/flow/commit/18f588b85ecdbf0bf760ac76e263e3020d39c584))

## [0.40.0](https://github.com/andyconley/flow/compare/v0.39.1...v0.40.0) (2026-10-02)

### Features

* **delivery:** bind logical work through Flow selection ([3a8d809](https://github.com/andyconley/flow/commit/3a8d809311e107cc8326d8b9d83d22a564b5c89b))
* **delivery:** integrate protocol v9 runtime ([05b7c48](https://github.com/andyconley/flow/commit/05b7c4831e841395fffe5cf92248f0ae23549cb0))
* **flow:** allow bounded repository acceptance probes ([6c2afaa](https://github.com/andyconley/flow/commit/6c2afaa06fd651461955aa21e5adb0d64c96f432))
* **ollama:** add managed local manager and editor ([5b04589](https://github.com/andyconley/flow/commit/5b045899ee7b91b6f432614a503414527b47b794))
* **receipts:** seal and verify v9 selection evidence ([fd5b6c4](https://github.com/andyconley/flow/commit/fd5b6c4cf45e3012d365c0c619397541f435d4ac))
* **runtime:** enable deterministic local-first delivery ([0111476](https://github.com/andyconley/flow/commit/0111476d332624e4582ce389754c32fcb328d60e))
* **runtime:** expose v9 uncertainty termination ([b150422](https://github.com/andyconley/flow/commit/b150422c1548240689e422e71b0d584d3eeaa38c))
* **selection:** add provider-neutral deterministic policy ([d9eb7b4](https://github.com/andyconley/flow/commit/d9eb7b41114bf64309161809bdabd99fb44e5479))

### Bug Fixes

* **adapters:** isolate hosted v9 edits by scope ([682ba21](https://github.com/andyconley/flow/commit/682ba219b3818f179838a18d152ba111d757d84b))
* **authority:** project v9 verification topology ([4223e83](https://github.com/andyconley/flow/commit/4223e8399116b7fc94b203fe2ff709427a49f362))
* **authority:** seal logical assignment frontier ([47e399c](https://github.com/andyconley/flow/commit/47e399c41255c00df181891f1347bde12606eeb6))
* **delivery:** fail closed across v9 evidence boundaries ([61d364a](https://github.com/andyconley/flow/commit/61d364acc395900e581b99ad06d1fde1b9265b1d))
* **flow:** accept alternate verifier handback ([21bd2b1](https://github.com/andyconley/flow/commit/21bd2b166e202abb69244714c91bef1e26e5936f))
* **flow:** accept bounded evidence-scale diffs ([abf2df8](https://github.com/andyconley/flow/commit/abf2df808a525d6a260c044c6f413e743cee6c4a))
* **flow:** accept fresh expansion authority roots ([caebf60](https://github.com/andyconley/flow/commit/caebf60041dd8b29b2697773c8614990137e635a))
* **flow:** align manager transport limits ([310e2a1](https://github.com/andyconley/flow/commit/310e2a1607f7ae051c25a8bfc45de1a8e73a422d))
* **flow:** allow bounded manager history ([4070dc2](https://github.com/andyconley/flow/commit/4070dc26f4b4289272bbe51be4ed2fe0afd56602))
* **flow:** bind test output into verifier evidence ([1d60ee2](https://github.com/andyconley/flow/commit/1d60ee2a663fd8255e5846f988011d3cf6f05f0b))
* **flow:** classify codex stdout failures ([4ef8ef5](https://github.com/andyconley/flow/commit/4ef8ef529839ce13558dd8cec003ffa0ca6ae1e1))
* **flow:** distinguish tracked edits from new files ([7e1d531](https://github.com/andyconley/flow/commit/7e1d531a713dd21273ec2c87c52aea6cf095dca5))
* **flow:** enforce independent verifier role ([a50f9ca](https://github.com/andyconley/flow/commit/a50f9ca909919769d9868b2c79f31aed2ad73b9e))
* **flow:** exclude untracked interpreter caches ([625a75c](https://github.com/andyconley/flow/commit/625a75c8a23b848fee05bf37ca9243ecab829659))
* **flow:** execute read-only evidence collector ([aaf748e](https://github.com/andyconley/flow/commit/aaf748ea7f7e6adae15275f8067a497a860dc4bc))
* **flow:** model evidence collector separately ([239dbdd](https://github.com/andyconley/flow/commit/239dbdd50f9883a21b08df462a01211a5bfbdb69))
* **flow:** raise magentic checkpoint bound ([2e63ba6](https://github.com/andyconley/flow/commit/2e63ba67e0e5f6cecf04dbe7207c19ef0a5b2001))
* **flow:** replay retained verifier evidence ([98911ac](https://github.com/andyconley/flow/commit/98911acda2ee5c133bb6393edb6c796d11bc594d))
* **flow:** route evidence collector in runtime ([ac614bc](https://github.com/andyconley/flow/commit/ac614bcba6d90ede493b5d77939047a19cc896db))
* **flow:** share chartered test command policy ([28fc97a](https://github.com/andyconley/flow/commit/28fc97a18d9a88c1b0903da8dda2889c553ef3ac))
* **flow:** validate authority-scoped expansion lineage ([5876374](https://github.com/andyconley/flow/commit/587637410a6c0ce51aee5582b400cd1bfe1da561))
* **hosted:** permit confined provider executable ([d810e98](https://github.com/andyconley/flow/commit/d810e9877fcded90fb3c623673cd2a41e5cab17d))
* **inspect:** preserve legacy ledger snapshots ([b117668](https://github.com/andyconley/flow/commit/b11766833d181ab1bb183a65f2e8726b34331e21))
* **inspect:** preserve legacy receipt split repair ([bdbca43](https://github.com/andyconley/flow/commit/bdbca4376a4aa9a5b4ba2044e72f3b632e7a99d1))
* **inspect:** validate protocol v9 execution evidence ([eba7286](https://github.com/andyconley/flow/commit/eba728682c25424440a0aeb497f47d713a488031))
* **ollama:** constrain manager choice to Flow frontier ([28860d7](https://github.com/andyconley/flow/commit/28860d79b1a2da99d4934ffb313c6b0ca9710796))
* **ollama:** harden structured edit application ([2d0cbc5](https://github.com/andyconley/flow/commit/2d0cbc51f95a8997bed0a36f773be54408997d0f))
* **ollama:** seal observed invalid editor output ([e447918](https://github.com/andyconley/flow/commit/e447918e9e3abef57fc4c2c3011de6464a94d091))
* **ollama:** seal observed invalid manager output ([0fe8574](https://github.com/andyconley/flow/commit/0fe8574564ab3230bd2f10d4f7b1d51150e42b1b))
* **ollama:** seal out-of-frontier manager decisions ([bdcf9ee](https://github.com/andyconley/flow/commit/bdcf9eea4a76fad391234d722760d6439a4aa51a))
* **receipts:** allow uncertain verifier termination ([c11aecf](https://github.com/andyconley/flow/commit/c11aecf221a8df58e609f40fbb5981b75afe33c4))
* **receipts:** bind failed evidence to provider actions ([f7558f7](https://github.com/andyconley/flow/commit/f7558f730f4b542d6c9f83eadd665db3cf468887))
* **release:** preserve predecessor runtime compatibility ([62bfc09](https://github.com/andyconley/flow/commit/62bfc09f1922559063bbb3d13799bb63195fc497))
* **runtime:** avoid sandboxed process inspection ([fbd465c](https://github.com/andyconley/flow/commit/fbd465cc723bb8dbbbd902a88477a5d485eed4b4))
* **runtime:** bind v9 ledger owner generation ([95c3106](https://github.com/andyconley/flow/commit/95c31069502a10bced0bbeff4d93825241d7c601))
* **runtime:** close v9 release integration gaps ([80121aa](https://github.com/andyconley/flow/commit/80121aa9e05e5bbe2c6fa029f906614195c4905e))
* **runtime:** constrain local manager output schema ([b90476d](https://github.com/andyconley/flow/commit/b90476dcefe6536c3033015c95109dc4b148115a))
* **runtime:** execute complete v9 verification topology ([f552ff6](https://github.com/andyconley/flow/commit/f552ff6f8aa2c9f7189334cf0b4964f163db4233))
* **runtime:** honor bounded manager assignment decisions ([7b59045](https://github.com/andyconley/flow/commit/7b5904597add0a39d1c0d08dea616150fe43946c))
* **runtime:** honor resumed delivery generation ([971bdc8](https://github.com/andyconley/flow/commit/971bdc8ac6530a1109100d218392243d361f5ed7))
* **runtime:** make v9 manager bootstrap deterministic ([a3d769a](https://github.com/andyconley/flow/commit/a3d769ad1630d694fc44296fdffd78c095f4fea0))
* **runtime:** seal v9 manager and recovery authority ([ae61b1f](https://github.com/andyconley/flow/commit/ae61b1fb83c32d075f7d19462ac06b812d0e8f83))
* **sandbox:** prevent provider self-modification ([f692c55](https://github.com/andyconley/flow/commit/f692c55bc1b72272013d9f30e3da04b8e6ec556c))
* **security:** confine hosted user data access ([3f6c897](https://github.com/andyconley/flow/commit/3f6c89789456651fa285e8b17dfd08280c255308))
* **security:** enforce v9 authority boundaries ([90df876](https://github.com/andyconley/flow/commit/90df8763d2e45448006ea34ab90bdb754af26a1b))
* **security:** fence v9 live authority ([f4be5f4](https://github.com/andyconley/flow/commit/f4be5f491bd46ccba9e97cfcb606742a70672882))
* **selection:** complete ranking and fallback lineage ([2cb3ca7](https://github.com/andyconley/flow/commit/2cb3ca70bec88991ef5875b0dae5131cd006d6f9))
* **selection:** replay runtime independence facts ([7e3c4dc](https://github.com/andyconley/flow/commit/7e3c4dc09a653809dd9600dcc2192672822ad01c))
* **selection:** require hosted authentication readiness ([bdb952f](https://github.com/andyconley/flow/commit/bdb952f7cef24d193a28aa0341210e025721df1c))
* **selection:** require projectable hosted credentials ([419c12c](https://github.com/andyconley/flow/commit/419c12cbf697aa5b844563d745c303cddc1aeeea))
* **verification:** derive v9 terminal truth from evidence ([5391f84](https://github.com/andyconley/flow/commit/5391f8474be5151a62a2ad8dcb7d54f0750cd01d))
* **verification:** require evidence-bound v9 pass ([7df9abd](https://github.com/andyconley/flow/commit/7df9abd7f697ab5d1fae2bbddcdb3f005ad719a3))

### Documentation

* **selection:** add provider operations runbook ([3316c65](https://github.com/andyconley/flow/commit/3316c65c26b1c77abe0493c7097c49adbe2a163a))

### Tests

* **delivery:** exercise collector and local verifier ([2f75953](https://github.com/andyconley/flow/commit/2f75953843cd21fc97c0d296f7c2a5278960fb1b))
* **runtime:** isolate provider overlay fixtures ([06604c8](https://github.com/andyconley/flow/commit/06604c8af1ed99f1d3d5af21e0bc2146f10b1fd0))
* **trace:** compare rounded event durations ([9dcb1fc](https://github.com/andyconley/flow/commit/9dcb1fc2d86c45436a46fdf0cedce110ce4a5fe0))

### Maintenance

* **sync:** merge latest main ([b2adc9f](https://github.com/andyconley/flow/commit/b2adc9fffc68824834ab126c4d0e28a9b6387e28))

## [0.39.1](https://github.com/andyconley/flow/compare/v0.39.0...v0.39.1) (2026-09-30)

### Bug Fixes

* **delivery:** wake every cancellable wait for a SIGTERM that races it ([73c033f](https://github.com/andyconley/flow/commit/73c033f0265f52a5482c46d29bae2efe4fc3dd43))

### Tests

* **maf:** make the MAF-gated tests pass with a real FLOW_MAF_PYTHON ([b3893de](https://github.com/andyconley/flow/commit/b3893ded969c85e4e8fe9439e5449d0625bd56e2))

## [0.39.0](https://github.com/andyconley/flow/compare/v0.38.3...v0.39.0) (2026-09-30)

### Features

* **contracts:** seal a lineage token budget and charge usage ([f246839](https://github.com/andyconley/flow/commit/f2468392965ef3d91c942ae9b353b0084fa7991a))
* **delivery:** add flow run trace ([d629b59](https://github.com/andyconley/flow/commit/d629b59c68fef0808b65c31fad0d56952015e07f))
* **delivery:** correlate manager identity, request files, grant history and process groups ([a51f4f1](https://github.com/andyconley/flow/commit/a51f4f1c0111620977789b0f1d6ec19d02fd6c0b))
* **delivery:** recover zero-send runtime failures ([b5080ca](https://github.com/andyconley/flow/commit/b5080ca596d86a04275239c1af836878ce996d29))
* **delivery:** seal token usage with a full-row comparison ([7ca8506](https://github.com/andyconley/flow/commit/7ca850692b667e1650904720047d3810adcccc7b))
* **delivery:** verify sealed receipts offline ([9e1d123](https://github.com/andyconley/flow/commit/9e1d123087b198224823fab1aadacd32b67c349c))
* **flow:** allow explicitly approved contract amendments ([2b63f48](https://github.com/andyconley/flow/commit/2b63f48838e4b63d0e6067c15b5ada416675b616))
* **flow:** automate implementation review handoff ([0f883b5](https://github.com/andyconley/flow/commit/0f883b529232c216b8616c5f6d64685dce4d6c66))
* **flow:** support read-only codex verifiers ([4faecf9](https://github.com/andyconley/flow/commit/4faecf9ce5df3fae3fa7f273b1b2c9de8ba282af))
* **ledger:** check the token budget before every paid grant ([e8d8af4](https://github.com/andyconley/flow/commit/e8d8af47a84558b05e1fbbc62a7d2c54ef167f09))
* **maf:** fence delivery on verified runtime ([af323b8](https://github.com/andyconley/flow/commit/af323b88915a2276c056e234ac53c3a46ac4b30a))
* **maf:** provision runtime during lifecycle updates ([734d99b](https://github.com/andyconley/flow/commit/734d99b14372dfb8b0d54f77258e9d0467e4406d))
* **maf:** require initialized child runtime ([cbadd46](https://github.com/andyconley/flow/commit/cbadd466bff077bcdd1dbcab95a92889d89a6d17))

### Bug Fixes

* **contracts:** charge unrecognised usage conservatively ([46cefbf](https://github.com/andyconley/flow/commit/46cefbf826c79bac781daa6d56ebab0284662df2))
* **delivery:** address the acceptance review of verify-receipt ([dfdce82](https://github.com/andyconley/flow/commit/dfdce82fba6bb662df8833e71be690cb8c982ee0))
* **delivery:** fence runtime startup successors ([a4a9485](https://github.com/andyconley/flow/commit/a4a9485444ab48c4f3ec819e1b9dfb99144b6e7c))
* **delivery:** reconcile startup successor claims ([7f7451d](https://github.com/andyconley/flow/commit/7f7451db545d3d9c3ec4c045552babca94dfb830))
* **delivery:** refine verify-receipt and seals after implementation review ([6106762](https://github.com/andyconley/flow/commit/610676298a3f42c37b4d18cd5ac5ed0c142501d4))
* **delivery:** wake supervisor waits for a SIGTERM that races select ([b80ea0f](https://github.com/andyconley/flow/commit/b80ea0f55aab491108e2f2d658558bd8a0d199f3))
* **flow:** accept code directory outputs ([88f2926](https://github.com/andyconley/flow/commit/88f2926182ae22810361d9cfb2204f6af2140944))
* **flow:** accept staged regression edits ([53182d4](https://github.com/andyconley/flow/commit/53182d489803fb223fa29376cd1bd0dad63ec67f))
* **flow:** allow approved lifecycle authority amendments ([8cafac9](https://github.com/andyconley/flow/commit/8cafac94b7ca4a45e041557fd80d6450bc04aca7))
* **flow:** allow future outputs in amendments ([32f5886](https://github.com/andyconley/flow/commit/32f58867bb33ab60b6b5a1a76081977f1329e74d))
* **flow:** automatically enter review after delivery ([e7a13ee](https://github.com/andyconley/flow/commit/e7a13ee3e532f04a315726e3a8191a868653e689))
* **flow:** classify codex startup failures ([7adeb28](https://github.com/andyconley/flow/commit/7adeb28669ed965eb3430c4c32e69390b9c6b9d4))
* **flow:** explain failed delivery receipts ([791da59](https://github.com/andyconley/flow/commit/791da59f73d540601d828d0b6c6a500a69f622f9))
* **flow:** honor directory regression scopes ([a8d41ee](https://github.com/andyconley/flow/commit/a8d41eeec9230a1b5886136f6c6ae288ca01f806))
* **flow:** honor specialist timeout ceiling ([5f76878](https://github.com/andyconley/flow/commit/5f76878e0fee98b0df8f4ef8da36f96a8467651d))
* **flow:** isolate codex runtime state ([4305107](https://github.com/andyconley/flow/commit/4305107f856e3a6dbee5fe173bdace31c7a09010))
* **flow:** own delivery handback commits ([6cb67e6](https://github.com/andyconley/flow/commit/6cb67e6288eaa24b15b0b30135f753f3df002c10))
* **flow:** reconcile maf runtime state and acceptance ([0ac1943](https://github.com/andyconley/flow/commit/0ac194317feedcc89bb662ee030be84fb504184e))
* **flow:** reopen amended successor delivery ([39db3fa](https://github.com/andyconley/flow/commit/39db3fa515121debaa8181b6ffd473d5e2a652c8))
* **flow:** report recoverable delivery truth ([8756b2c](https://github.com/andyconley/flow/commit/8756b2c794e1f48e238897a9c46261da8ef5cf19))
* **flow:** require verifier pass before handback ([7cabef4](https://github.com/andyconley/flow/commit/7cabef477d4b49af148d6bc3cb7e5f7878ada262))
* **flow:** reseal delivery authority on amendment ([5d5a0db](https://github.com/andyconley/flow/commit/5d5a0db68aac90bc261d164f53b76ea2760e91e5))
* **flow:** route scouts directly into review ([bfc5a05](https://github.com/andyconley/flow/commit/bfc5a053b2aea96ac81f221e9d7489a8969ff7fe))
* **flow:** scope budgets to delivery authority ([0f4a1dc](https://github.com/andyconley/flow/commit/0f4a1dca3f8fbe56ea4403668092246a591382fd))
* **flow:** stop exhausted producer loops ([31ce1d6](https://github.com/andyconley/flow/commit/31ce1d61e67adaaea2d2170013ab3b114e471217))
* **flow:** stream provider evidence without size rejection ([94dac0c](https://github.com/andyconley/flow/commit/94dac0c6a94ea6672ec172b68ef8788a0e6767f2))
* **flow:** support full chartered test suites ([faf6613](https://github.com/andyconley/flow/commit/faf661315dedb2b6e3e64c5892c60689bcb62353))
* **flow:** support review refinement ([47c8719](https://github.com/andyconley/flow/commit/47c8719608b511c868c72e654c50eae3d6fd7ae6))
* **flow:** validate delivery plans and manager turns ([b8fe726](https://github.com/andyconley/flow/commit/b8fe726b9861cea9323028b6bf43319c19bf478d))
* **flow:** validate nested chartered edits ([9ff5372](https://github.com/andyconley/flow/commit/9ff5372a8e02d232094f9344c41fabad8edd6102))
* **flow:** validate read-only codex verifiers ([d8cb61a](https://github.com/andyconley/flow/commit/d8cb61a31606fa8a64314790d36d29c0c43f08be))
* **flow:** validate shaper intent and directory scopes ([790b169](https://github.com/andyconley/flow/commit/790b169464dfa58775c63a65d0b55fc47c6bb2fd))
* **flow:** verify regression deltas ([f726eb7](https://github.com/andyconley/flow/commit/f726eb7516a8f57b231d9aabe127912f6c5c04cc))
* **flow:** verify successor receipts by authority ([20f15df](https://github.com/andyconley/flow/commit/20f15df50e8262264ae5fc960935a31d62e91a18))
* **lifecycle:** bridge managed runtime activation ([5d03ca4](https://github.com/andyconley/flow/commit/5d03ca443cd75703cb871561d60441d9d561a402))
* **maf:** bind pointer to final runtime path ([f0ba438](https://github.com/andyconley/flow/commit/f0ba438966bcfdd5c49e1818905ca75386b441d6))
* **maf:** bind runtime compatibility to readiness ([73f4b6b](https://github.com/andyconley/flow/commit/73f4b6b6ea30d67c5e70d1c8ff137fa6c2548b91))
* **maf:** distinguish stale runtime locks ([4fa77a8](https://github.com/andyconley/flow/commit/4fa77a87cd32067b6a5468650f92c1d9ba85b587))
* **maf:** enforce readiness and rollback boundaries ([6ac89c6](https://github.com/andyconley/flow/commit/6ac89c6a65079e8e78a0d24733597b6a0a8b72d0))
* **maf:** harden runtime recovery and provisioning ([adc79ce](https://github.com/andyconley/flow/commit/adc79cef815499196547cf8e3e4d24d147000d49))
* **maf:** preserve base install on unsupported hosts ([1ca2695](https://github.com/andyconley/flow/commit/1ca2695085306af6e435ec8c441e443b5520b4f0))
* **maf:** preserve optional runtime compatibility ([e1c6b2d](https://github.com/andyconley/flow/commit/e1c6b2d2fc2317ef1ea714e5cad5e9c178c431d5))
* **maf:** separate runtime overrides from provisioning ([9aafc9d](https://github.com/andyconley/flow/commit/9aafc9dd6f33d4bf82496a5343831b60118ef242))
* **maf:** verify imports before readiness ([4099e9e](https://github.com/andyconley/flow/commit/4099e9ec26c54c0d1d89ccb36a3c08bc26a19376))
* **maf:** verify installed runtime contents ([eea7bd4](https://github.com/andyconley/flow/commit/eea7bd43bb0717a46d6e238806511902e324dafb))
* **runstate:** separate delivery control from lifecycle history ([2fdf6b1](https://github.com/andyconley/flow/commit/2fdf6b1da6b860fecc8309b194f39752045f774e))
* **tests:** restore the release candidate suite ([60c2d1f](https://github.com/andyconley/flow/commit/60c2d1ff8e8fab3db94eb280f295604d4ff07516))

### Documentation

* **backlog:** promote solution-amends-approved-definition gap ([744b2d8](https://github.com/andyconley/flow/commit/744b2d89a50f703c0554b8b0188f3bc35ae6deac))
* **delivery:** record ADR 0020 and operational handback ([d1bcc5f](https://github.com/andyconley/flow/commit/d1bcc5f6c1f463a09122bdba96b82d285ee7856d))
* **flow:** plan codex-led provenance refinement ([e53c5bb](https://github.com/andyconley/flow/commit/e53c5bb4b81ef67b07c69c1fe32d7e6527bfd5e1))
* **flow:** plan executable provenance refinement ([a5c9d1d](https://github.com/andyconley/flow/commit/a5c9d1d135ea16ba3ca2631ced8a0d560606490e))
* **flow:** plan hybrid provenance refinement ([30b61b1](https://github.com/andyconley/flow/commit/30b61b1067d29ceb8b73511148d6450d277bfa0d))
* **flow:** plan review provenance core ([0a9ea2a](https://github.com/andyconley/flow/commit/0a9ea2af329afe8ae480c0a492dba440d56192d5))
* **flow:** plan review provenance refinement ([f384104](https://github.com/andyconley/flow/commit/f38410455951e5fb7585179910a38e57357c653e))
* **flow:** plan runner-compatible provenance refinement ([33d7961](https://github.com/andyconley/flow/commit/33d79617200bd14929c4d4051b192622ec496af5))
* **flow:** plan shaper intent approval validation ([d829717](https://github.com/andyconley/flow/commit/d82971767bf3422192cfdb1ed2dfb58aaf32f35a))
* **flow:** record delivery envelope refusal ([3d465dc](https://github.com/andyconley/flow/commit/3d465dc909202c5c3dff43325706fdf63380b30a))
* **flow:** record delivery lead dispatch refusal ([abe6e1c](https://github.com/andyconley/flow/commit/abe6e1ccd1234f2d5d09a77bca85b941fe541e0f))
* **flow:** record maf readiness review findings ([4b5b41e](https://github.com/andyconley/flow/commit/4b5b41ed12583b91ed21e2b29ec5947b26d80c6a))
* **flow:** record maf runtime handback ([3c9d959](https://github.com/andyconley/flow/commit/3c9d95995ca87afcff261cf1369195a63c1b9e87))
* **flow:** record recovered scope refusal ([e9a0e19](https://github.com/andyconley/flow/commit/e9a0e19dc500cfbdfbda9e697ad4cc164b65641e))
* **flow:** seal bounded producer timeout ([72be002](https://github.com/andyconley/flow/commit/72be002e0477d1106377d7e6790c5f44734a4b70))
* **flow:** seal claude delivery interruption ([b8821a3](https://github.com/andyconley/flow/commit/b8821a31f99245a5b3a751284517020c787b1f86))
* **flow:** seal claude edit timeout ([f449eeb](https://github.com/andyconley/flow/commit/f449eeb0cd376213735ad4bd89885991080c26d6))
* **flow:** seal codex stream interruption ([a675374](https://github.com/andyconley/flow/commit/a67537423fa36954ae401c84ba53c8c53d08ffbf))
* **flow:** start codex-led implementation ([62dda0f](https://github.com/andyconley/flow/commit/62dda0fff69781a0fecaec6e88d8a36ab7c7a841))
* **flow:** start executable provenance implementation ([9f3aebe](https://github.com/andyconley/flow/commit/9f3aebed57c5c2b861aca20ff744fd565019baf9))
* **flow:** start hybrid provenance implementation ([b8420d4](https://github.com/andyconley/flow/commit/b8420d440804ad1c72a6300013e520964aa0cf06))
* **flow:** start review provenance core ([5ac4334](https://github.com/andyconley/flow/commit/5ac43343b83e2b1c9168508ebd3609ad40251771))
* **flow:** start review provenance implementation ([12f46e6](https://github.com/andyconley/flow/commit/12f46e691b12d0bfccbf1199bb6406a8d74ce77f))
* **flow:** start runner-compatible implementation ([e6ee20c](https://github.com/andyconley/flow/commit/e6ee20c3d4828b8dfecd738cb66036da379350a6))
* **flow:** start shaper intent validation ([76136c2](https://github.com/andyconley/flow/commit/76136c28eda6162f6a7e42aca23ce19279e09ee1))
* **maf:** align runtime readiness guidance ([ba5e947](https://github.com/andyconley/flow/commit/ba5e9479192814bb0b6532d305ef2cc7ecd36994))
* **maf:** record runtime readiness boundary ([6c0414d](https://github.com/andyconley/flow/commit/6c0414dddc07bde02cf83c85c127eedb3a2230d0))
* **maf:** synchronize runtime recovery help ([d1b6f36](https://github.com/andyconley/flow/commit/d1b6f36616096923f25f6d13bb728dfb756c11bc))
* **run:** accept step5-operational-handback review ([87b99ba](https://github.com/andyconley/flow/commit/87b99ba259ca6b6b3b85177169a81e9361eda58a))
* **run:** approve step5-operational-handback plan ([be5937b](https://github.com/andyconley/flow/commit/be5937bd4ca10823c49d43b9098785942eee3507))
* **run:** archive step5-operational-handback ([ffc4ffd](https://github.com/andyconley/flow/commit/ffc4ffd41f57e17944eb37b205b4a30d0a9ad2d8))
* **run:** define step5-operational-handback ([e370449](https://github.com/andyconley/flow/commit/e37044938137956f237f78be1faa49befc11fc62))
* **run:** hand back step5-operational-handback ([2d44392](https://github.com/andyconley/flow/commit/2d44392e8ff75ac260c5763d586d076baa44bc86))
* **state:** record the RS1 resolution ([a90b6e4](https://github.com/andyconley/flow/commit/a90b6e496d649a250ae1e5a49aa4655dc830675d))
* **state:** step5-operational-handback ready for review ([a7006fa](https://github.com/andyconley/flow/commit/a7006fa5f61a97387b8100ac00f4a71448acd440))

### Tests

* capture delivery owner projection defect ([d1a929c](https://github.com/andyconley/flow/commit/d1a929cfbf209f9ac8a46a6c85d3ea23fe7eb486))
* **codex:** keep the fixture CODEX_HOME for the later worker calls ([be924bd](https://github.com/andyconley/flow/commit/be924bd1d537d97a27ae4a0a1e312d2733170792))
* **delivery:** cover later startup successor lineage ([8450b93](https://github.com/andyconley/flow/commit/8450b93356d0384e939783708431f3fdce521b0c))
* **delivery:** cover runtime startup successor fence ([30738d3](https://github.com/andyconley/flow/commit/30738d3786078009ba1bfe359eab09662dfab662))
* **flow:** isolate legacy overlays from host installs ([faa830b](https://github.com/andyconley/flow/commit/faa830beeab4d2db8b801980553fb54e7bcd1dc4))
* **flow:** keep an inherited FLOW_PYTHON out of installer selection tests ([7d74d02](https://github.com/andyconley/flow/commit/7d74d02a545a42a108a96c069ba52b311836cf12))
* **flow:** skip managed runtime installs without wheelhouse ([18338ba](https://github.com/andyconley/flow/commit/18338bad0475400644cd82fff4aef7a33439d4f2))
* **flow:** skip release-mode update apply without managed wheels ([f1fecd2](https://github.com/andyconley/flow/commit/f1fecd28332e7bd35ea2d59e6bee5c49612e1851)), closes [#72](https://github.com/andyconley/flow/issues/72)
* **maf:** centralize managed wheelhouse fixture ([1b5696b](https://github.com/andyconley/flow/commit/1b5696b675d89fc97c48242af8a59fb7e667d501))
* **maf:** cover runtime-aware install surfaces ([0241c31](https://github.com/andyconley/flow/commit/0241c3133d66c610d81c23d1d4ecf0b50779d32f))
* **maf:** cover strict readiness diagnostics ([e5ea9c1](https://github.com/andyconley/flow/commit/e5ea9c18266317994958ac41e3d2eb1c4c59ffdc))
* **maf:** inject offline runtime into install fixtures ([27491f6](https://github.com/andyconley/flow/commit/27491f6a2d8e020e59f7b22a0989b091e2836713))
* **maf:** make managed runtime tests hold on hosts without wheels ([b3df651](https://github.com/andyconley/flow/commit/b3df651028800252c517178c4edd05452d0bb0d5))
* **maf:** prove hermetic child identity handshake ([61ffb9e](https://github.com/andyconley/flow/commit/61ffb9e2e0dff3223a3b7a1adda4f5296daf5606))
* **maf:** prove optional runtime recovery boundaries ([a789124](https://github.com/andyconley/flow/commit/a78912455b29aeb08b3b522c8b215fa33ff94cb9))
* **maf:** provision managed runtime in lifecycle fixtures ([c09f247](https://github.com/andyconley/flow/commit/c09f247a2e19ec277d4d5c661d7d7735aaee7c93))
* **maf:** record readiness fence mutation proof ([c6466fe](https://github.com/andyconley/flow/commit/c6466fe1cdcdecd943c302544e3283639e6b14fd))
* **runtime:** provision maf before all-target smoke ([2e39aa3](https://github.com/andyconley/flow/commit/2e39aa3956baad76ba1a438514962a1277125b31))

### Build System

* **maf:** enforce locked wheel artifacts ([33057c7](https://github.com/andyconley/flow/commit/33057c74eceab9b2269ecd617cdaa19dc40a498c))
* **maf:** lock resolved runtime inventory ([ff3d531](https://github.com/andyconley/flow/commit/ff3d531ce5c492fe96661fc12b877db4d58a424b))

### Continuous Integration

* **release:** pin Flow to the setup-python 3.12 on macOS release jobs ([8ef00bc](https://github.com/andyconley/flow/commit/8ef00bc9cf2ee6d9264e3d2f83ef63c6e7da7917)), closes [#80](https://github.com/andyconley/flow/issues/80)
* **release:** validate candidates and published releases on macOS arm64 ([54cd270](https://github.com/andyconley/flow/commit/54cd270788a188a9b5bb7990592b0c94aeac326e))

### Maintenance

* merge current main into review handoff fix ([5e18e68](https://github.com/andyconley/flow/commit/5e18e68c2e40a3650b591691bf9e8b41ee6f8bc4))

## [0.38.3](https://github.com/andyconley/flow/compare/v0.38.2...v0.38.3) (2026-09-28)

### Documentation

* **run:** accept v8-live-validation-3 review ([5023ddd](https://github.com/andyconley/flow/commit/5023ddd2d866b4c3487e5be4eb5bcc512ea54bdb))
* **run:** archive v8-live-validation-3 ([bd91a09](https://github.com/andyconley/flow/commit/bd91a09b3f27f0aee3b39e3f50f05f6cfe109e75))
* **run:** correct v8-live-validation-3 evidence after acceptance review ([a6bf108](https://github.com/andyconley/flow/commit/a6bf10864219498858ec8664908b50fb991f85a8))
* **run:** define v8-live-validation-3 ([112d0d6](https://github.com/andyconley/flow/commit/112d0d6e25dac6e0d294948fdf1f9e5d91126dea))
* **run:** plan v8-live-validation-3 ([a28f8b0](https://github.com/andyconley/flow/commit/a28f8b06f0d14d530581feb6454d877e8e3a043b))
* **run:** record v8-live-validation-3 live evidence and handback ([80edda4](https://github.com/andyconley/flow/commit/80edda46992fd873f1cad6f6c438ce63cb2900c2))

## [0.38.2](https://github.com/andyconley/flow/compare/v0.38.1...v0.38.2) (2026-09-27)

### Documentation

* **cli:** document flow run decide-expansion ([2fb98d3](https://github.com/andyconley/flow/commit/2fb98d3c29176ca8ee45e67a7b84bb0ac0eee466))
* **cli:** tighten decide-expansion refusal descriptions ([ab3aefb](https://github.com/andyconley/flow/commit/ab3aefb16f2df7fa61b961317641352071182417))

## [0.38.1](https://github.com/andyconley/flow/compare/v0.38.0...v0.38.1) (2026-09-27)

### Documentation

* **run:** archive step5-cancellation ([12c7885](https://github.com/andyconley/flow/commit/12c788557e042dd7813237cb5f8a8e905ae35006))

## [0.38.0](https://github.com/andyconley/flow/compare/v0.37.1...v0.38.0) (2026-09-27)

### Features

* **delivery:** abandon stuck attempts and add the lead CLI and stuck scan ([1632044](https://github.com/andyconley/flow/commit/1632044c57954f0af07c11528713d90e8d0f5b1c))
* **delivery:** cancel a live attempt cooperatively ([1050db2](https://github.com/andyconley/flow/commit/1050db2c2efedecd04eaa4a76b4c479a96b43f87))
* **delivery:** record process identity for every dispatching parent ([0973be1](https://github.com/andyconley/flow/commit/0973be1a8546591581326e91af3ab751f57de001))
* **ledger:** seal cancelled and abandoned attempts with their uncertainty ([5bf826b](https://github.com/andyconley/flow/commit/5bf826bd9e30a6290f052d2a639e1eb18897b6a3))

### Bug Fixes

* **delivery:** harden cancel and abandon after review ([b066309](https://github.com/andyconley/flow/commit/b0663091b3cd29ae01eaaae4738a54fb6acfa9ac))
* **delivery:** keep reaping safe under EPERM and foreign owners after acceptance review ([a16fea4](https://github.com/andyconley/flow/commit/a16fea4e2887378432880ac6fd0f811b1fd05df7))

### Documentation

* **delivery:** record ADR 0019 and step 5 cancellation ([ac3aa4c](https://github.com/andyconley/flow/commit/ac3aa4cdb49a6a3e79a5046076fbffbd10b2e063))
* **run:** abandon the stuck v8-live-validation attempt ([84b4d8d](https://github.com/andyconley/flow/commit/84b4d8d1b7549c5f6bbc669a9ab821590a7aa973))
* **run:** accept step5-cancellation review ([a5f9fba](https://github.com/andyconley/flow/commit/a5f9fba7d3be38967b1802df00c06f5d1d82a8a8))
* **run:** approve step5-cancellation plan ([62a4d5f](https://github.com/andyconley/flow/commit/62a4d5f5975ed843de74f5fda60370b0fd4569d8))
* **run:** define step5-cancellation ([661b294](https://github.com/andyconley/flow/commit/661b294a3abc2decfbfef835150c232450ff7e86))
* **run:** record step5-cancellation acceptance review ([70e5974](https://github.com/andyconley/flow/commit/70e5974500ee0e9f2b24c0d7bcbe632e39b6d5e5))
* **run:** record step5-cancellation implementation evidence and handback ([0d3787f](https://github.com/andyconley/flow/commit/0d3787f45fa31f4869836e58bbfd362e0e0752d8))

## [0.37.1](https://github.com/andyconley/flow/compare/v0.37.0...v0.37.1) (2026-09-27)

### Bug Fixes

* **delivery:** report a chartered no-edit outcome distinctly ([91e567b](https://github.com/andyconley/flow/commit/91e567bea9ab6b7d34a87bb15612d82665ca516e))
* **delivery:** tell the manager the editor gets one call ([fdb112b](https://github.com/andyconley/flow/commit/fdb112bb5bedf7b4ec35ed9d35cd6efeb1afeb23))

### Documentation

* **backlog:** promote two repeated capability gaps ([8d38312](https://github.com/andyconley/flow/commit/8d38312e8c6b20e5e167ad50d65dcb177bffd842))
* **run:** accept producer-turn-contract review ([bd0e9e0](https://github.com/andyconley/flow/commit/bd0e9e00230ff185ecb223d0d974570f1ca6dbc6))
* **run:** accept v8-live-validation-2 review ([444bf6a](https://github.com/andyconley/flow/commit/444bf6a552bd294384d142814a34b58a6fcb314d))
* **run:** archive producer-turn-contract ([94f2910](https://github.com/andyconley/flow/commit/94f291071ab1a1b15ef23c33ec794661c921c81e))
* **run:** archive v8-live-validation-2 ([35f6df4](https://github.com/andyconley/flow/commit/35f6df4d4b4d71e019d2da721c6b9d0c70173742))
* **run:** attempt 2 preflight for v8-live-validation-2 on v0.37.0 ([dace757](https://github.com/andyconley/flow/commit/dace75786d0dc3725c5cb37799da42e8f55f04f9))
* **run:** define and plan producer-turn-contract ([fd4954b](https://github.com/andyconley/flow/commit/fd4954b640ff738f8712ff16150e4509c4abe0e3))
* **run:** define v8-live-validation-2 ([e21ec89](https://github.com/andyconley/flow/commit/e21ec895b54ec42734da4c86342052549c473bf0))
* **run:** plan v8-live-validation-2 ([0ccba86](https://github.com/andyconley/flow/commit/0ccba869fd7afdef1b744fac6c143b0a0eca5dbb))
* **run:** re-run v8-live-validation-2 preflight on v0.36.2 ([eb1dfa2](https://github.com/andyconley/flow/commit/eb1dfa2536e8bc95b8937d6faf7a63549974fe8a))
* **run:** record producer-turn-contract implementation evidence ([39f66c7](https://github.com/andyconley/flow/commit/39f66c7fe4298fd272201cd89cb883a59ffb960e))
* **run:** record v8-live-validation-2 attempt 1 ([4156071](https://github.com/andyconley/flow/commit/415607120d8534c26e48ad38e7ed93f76ee0a9af))
* **run:** record v8-live-validation-2 attempt 2 ([81181cc](https://github.com/andyconley/flow/commit/81181cc2182b5caaed5692f4fe5f753b3046bc76))
* **run:** record v8-live-validation-2 preparation and D3 finding ([4d51c18](https://github.com/andyconley/flow/commit/4d51c183dd392c138f31da5bdec7b87d8a31bfd8))
* **run:** record v8-live-validation-2 results and handback ([8847642](https://github.com/andyconley/flow/commit/8847642ba1316ca497e1c0b8de2b055bfd833fa3))

### Code Refactoring

* **delivery:** extract the execution facts builder ([29c9c6a](https://github.com/andyconley/flow/commit/29c9c6a7b86caa7fd166b14e827ed6ffbbd046f0))

### Tests

* **delivery:** pin the complete-edit phrase in the one-call fact ([46dbe23](https://github.com/andyconley/flow/commit/46dbe23b6ce1fcfd55ccbcf5204142870c50d955))

## [0.37.0](https://github.com/andyconley/flow/compare/v0.36.2...v0.37.0) (2026-09-26)

### Features

* **cli:** record manager progress repairs in the ledger and receipt ([40249cb](https://github.com/andyconley/flow/commit/40249cbab780d52fafc4c2a16ccdb522f3c019c9))
* **runtime:** add shared manager progress parser ([5c3a4f1](https://github.com/andyconley/flow/commit/5c3a4f1723226c8c9574085c3b5b0435cd3429bf))

### Bug Fixes

* **cli:** replay headroom-granted manager calls during recovery ([0ff2387](https://github.com/andyconley/flow/commit/0ff2387df04b5ac6073264c8f07843cc13bdf953))
* **runtime:** keep the runner and Flow on one progress decision ([b377351](https://github.com/andyconley/flow/commit/b377351c7d36e4b371f540391d805583557525cb))
* **runtime:** repair or retry malformed manager progress ([0dddf5f](https://github.com/andyconley/flow/commit/0dddf5f09e417d7f9c7642e9dc7b0d88aca2c4ba))
* **runtime:** treat a too-deep progress reply as unparsable ([54c271a](https://github.com/andyconley/flow/commit/54c271a49db97c132feffdf2091f7ba8548a2418))

### Documentation

* **adr:** note the shared round-trip check and seal-time block absence ([81531e0](https://github.com/andyconley/flow/commit/81531e009ddea37e2169ae4fd1eac1880e3bd8fc))
* **adr:** record manager progress repair and bounded retry ([454b34d](https://github.com/andyconley/flow/commit/454b34de9cb6bc98694710f9fe24728d53769cf8))
* **backlog:** promote two repeated capability gaps ([aaf8195](https://github.com/andyconley/flow/commit/aaf81959fd8a7bb5b28a6e96e037d95be4eb44a5))
* **run:** accept manager-progress-retry review ([529b1dd](https://github.com/andyconley/flow/commit/529b1dd7a8a9cb9f470ef2fe7a79d52fd5b66ead))
* **run:** archive manager-progress-retry ([085cb3a](https://github.com/andyconley/flow/commit/085cb3a08067acad8c40a8309b6e4c1f6fd2be44))
* **run:** define and plan manager-progress-retry ([7d0330e](https://github.com/andyconley/flow/commit/7d0330e50a70b839600fd6541fad819704035214))
* **run:** record manager-progress-retry validation and handback ([954fbe4](https://github.com/andyconley/flow/commit/954fbe4a3f066c41c20f4d1424d5f23d6e383900))

## [0.36.2](https://github.com/andyconley/flow/compare/v0.36.1...v0.36.2) (2026-09-26)

### Bug Fixes

* **cli:** disable model thinking on Ollama verifier calls ([f8e8c18](https://github.com/andyconley/flow/commit/f8e8c18d1a136df7a60fbec2daa49e6f4b89826c))

### Documentation

* **run:** archive ollama-verifier-think scout ([66c0d3a](https://github.com/andyconley/flow/commit/66c0d3a4cbde755b05e81c643d0249ba8c60df6f))

## [0.36.1](https://github.com/andyconley/flow/compare/v0.36.0...v0.36.1) (2026-09-26)

### Bug Fixes

* **cli:** let Claude edit turns stream past 1 MiB ([ab00060](https://github.com/andyconley/flow/commit/ab00060f6b8bbaef97e39dbc438713c7cb43ce29))
* **run:** drop dangling symlink from v8-live-validation evidence ([1037beb](https://github.com/andyconley/flow/commit/1037bebe18ac3dc199f6f0bb1d28e5ad4ae80745))
* **scripts:** escape pipes in generated help tables ([3e44cf1](https://github.com/andyconley/flow/commit/3e44cf10347b07c60f25c5818b29eee87d462e5f))

### Documentation

* **backlog:** promote three repeated capability gaps ([cdeb3d7](https://github.com/andyconley/flow/commit/cdeb3d79db449ec6494df323b8a14c7d5f540fed))
* **run:** accept v8-live-validation review ([b896cca](https://github.com/andyconley/flow/commit/b896cca9a27320b5ade794bbb8285482525f0c3f))
* **run:** archive edit-worker-stream-cap scout ([98dc483](https://github.com/andyconley/flow/commit/98dc483a5c018eee34194a1368cf574f8b6e3f74))
* **run:** archive v8-live-validation ([507c2dd](https://github.com/andyconley/flow/commit/507c2dd9586e685369ee426fdf47d74e74172e2b))
* **run:** define v8-live-validation ([9ad995b](https://github.com/andyconley/flow/commit/9ad995bbbcf59b53a3d41c794fa5fa331ea687cc))
* **run:** plan v8-live-validation ([5d02493](https://github.com/andyconley/flow/commit/5d0249340d7408d88d1c90d738aa241b245ab10d))
* **run:** record v8-live-validation assignment outputs and handback ([e591e55](https://github.com/andyconley/flow/commit/e591e55c8946c5efb494a39b3334cd29b68b7159))
* **run:** record v8-live-validation attempt 1 findings ([56062d2](https://github.com/andyconley/flow/commit/56062d260c9e984b14c109982769c029a6ce4956))
* **run:** record v8-live-validation preparation evidence ([c1c4517](https://github.com/andyconley/flow/commit/c1c451797e05a906e00b9d5e437bd1b47108eb7a))

## [0.36.0](https://github.com/andyconley/flow/compare/v0.35.3...v0.36.0) (2026-09-26)

### Features

* **cli:** add flow run decide-expansion ([0bcff10](https://github.com/andyconley/flow/commit/0bcff10784636e455d40247ad2e8ba5f8b0a9c26))
* **contracts:** seal delegated expansion headroom in the charter ([2b9e045](https://github.com/andyconley/flow/commit/2b9e0458d7d5cc8a499e0f532bfc45d98d3e95b1))
* **gateway:** pause chartered delivery on escalated expansion ([cb0c237](https://github.com/andyconley/flow/commit/cb0c23786dd552271613e3843c337dab8c002428))
* **ledger:** record expansion requests and grant within headroom ([d414ca5](https://github.com/andyconley/flow/commit/d414ca5edf9ba2f52fb1fa021b6867ade18678a5))
* **receipts:** record and verify expansion requests and grants ([ceb060e](https://github.com/andyconley/flow/commit/ceb060e8353ff924de1a89338bc059ea18396054))
* **recovery:** resume expansion pauses by replaying under the grant ([ea42d4e](https://github.com/andyconley/flow/commit/ea42d4e55bd88c4209ec5d53bf9ac226578a8bdb))

### Bug Fixes

* **expansion:** close review gaps in pause recovery and sealing ([31ac27b](https://github.com/andyconley/flow/commit/31ac27b34a8d1d2856a6157018e1973136d59fb8))
* **expansion:** harden decisions and denial binding from acceptance review ([1d5ec46](https://github.com/andyconley/flow/commit/1d5ec46076320fa1128835647a3783067f541682))

### Documentation

* refresh MAF adoption status through v0.35.2 ([b8cae87](https://github.com/andyconley/flow/commit/b8cae87a75e89119c049d936a2ca902e6d92f4f7))
* **run:** accept shaper-expansion-approval review ([79a716d](https://github.com/andyconley/flow/commit/79a716d1bcf490bcbfce098bf0c870a981581b18))
* **run:** archive shaper-expansion-approval ([ce1e11f](https://github.com/andyconley/flow/commit/ce1e11fd37db87aa9fd746405f801b588366c5a8))
* **run:** define, solution, and plan shaper-expansion-approval ([a33454d](https://github.com/andyconley/flow/commit/a33454dd510756f5ed610dd806ea5a35d19a8b1e))
* **run:** record shaper-expansion-approval implementation evidence ([4c417a4](https://github.com/andyconley/flow/commit/4c417a44831b5d5bd4f17a5c4dfbc6063b3f8404))

### Tests

* **maf:** prove expansion replay end to end ([9ab48c5](https://github.com/andyconley/flow/commit/9ab48c5607d5af1662163a3009b3d4b6509e3b91))

## [0.35.3](https://github.com/andyconley/flow/compare/v0.35.2...v0.35.3) (2026-09-25)

### Documentation

* promote project-test-command-declaration to the backlog ([ccdb7b7](https://github.com/andyconley/flow/commit/ccdb7b7246dabd18cce552dfd854bfa646febc78)), closes [#35](https://github.com/andyconley/flow/issues/35)

## [0.35.2](https://github.com/andyconley/flow/compare/v0.35.1...v0.35.2) (2026-09-25)

### Bug Fixes

* **verifier:** let local v8 verifiers satisfy the JSON contract ([3c47fdd](https://github.com/andyconley/flow/commit/3c47fdd1191b8b5ce5f71048100281f510be7be7))

### Documentation

* archive local-verifier-json-contract scout run ([b02a27f](https://github.com/andyconley/flow/commit/b02a27f810495ac94036beb0889e7d294665d1a7))

### Maintenance

* accept and archive two shipped runs; record the live verifier check ([862c2cb](https://github.com/andyconley/flow/commit/862c2cbaff305c859a7f3f4e81ed9e4b5970edaa))

## [0.35.1](https://github.com/andyconley/flow/compare/v0.35.0...v0.35.1) (2026-09-25)

### Documentation

* **backlog:** promote four capability gaps from the workbreakdown Slice A run ([2a3325e](https://github.com/andyconley/flow/commit/2a3325ea72a77da5757fa85137475314355ebf61))

### Maintenance

* archive two accepted runs, block six superseded ones ([6a65d08](https://github.com/andyconley/flow/commit/6a65d081c7d406d550c23f8b5dd4b0c51bfd4af9)), closes [#21](https://github.com/andyconley/flow/issues/21)
* block seven superseded runs and refresh current state ([146edbe](https://github.com/andyconley/flow/commit/146edbe9905b1d47d9f99c377ca5a0cd58702e68))

## [0.35.0](https://github.com/andyconley/flow/compare/v0.34.1...v0.35.0) (2026-09-25)

### Features

* **cli:** route v8 resolve-execution through a fenced chartered route ([3561c8e](https://github.com/andyconley/flow/commit/3561c8e17a66103de8c4d7d656bb66ba48074390))
* **delivery:** bind resolutions at continuation ([7e94e84](https://github.com/andyconley/flow/commit/7e94e840ca5f5f5c0a07379cb83cb5244e0bd374))
* **delivery:** guide each blocker in inspection and point refusals to it ([3d6cec2](https://github.com/andyconley/flow/commit/3d6cec212d1e64ddc3ae0811f3cf3d46a6a44c5e))
* **delivery:** link successor attempts and count limits across the lineage ([15e15b4](https://github.com/andyconley/flow/commit/15e15b4748df9be56e5766c917911e385d598f39))
* **delivery:** refuse a chartered worktree that contains the project .flow ([c4a613d](https://github.com/andyconley/flow/commit/c4a613db8942907f30dce8a1ba888a9f0c357bc7))
* **delivery:** seal superseded v8 attempts and guard lead changes on the ledger ([c67d18f](https://github.com/andyconley/flow/commit/c67d18f70259859c7c625878c2e57aa487d31f67))
* **ledger:** refuse the no-dispatch regrant for protocol v8 ([08b35bf](https://github.com/andyconley/flow/commit/08b35bf7aa1414ff43d68c879251c593b92baf7f))
* **ledger:** resolve a v8 action from its stored response observation ([f6b5ea9](https://github.com/andyconley/flow/commit/f6b5ea948bde5e354fa755f02e9b67fdc0a40630))

### Bug Fixes

* **delivery:** close the implementation review gaps ([c90d58c](https://github.com/andyconley/flow/commit/c90d58c0f1690a3314afa00e52f0834b2a7bb8bc))
* **delivery:** close the lead-change and lineage gaps found in review ([e16e8bd](https://github.com/andyconley/flow/commit/e16e8bd00a938b7eb744d07ca91d511739e5b01f))
* **delivery:** seal v8 receipts only when lineage usage matches the ledger ([db64c9d](https://github.com/andyconley/flow/commit/db64c9d45a850375c040884ad30d0da4d7c5cd99))
* **ledger:** open send_lock without following symlinks ([4331765](https://github.com/andyconley/flow/commit/4331765832fca2f6e12b98fe3fa3301f98352e5d))
* **ledger:** refuse operator resolution of a v8 attempt in resolve_unknown ([2c1f9eb](https://github.com/andyconley/flow/commit/2c1f9eb92ad27dc3c4866e00ee588fa9e2e0d304))

### Documentation

* **adr:** amend ADR 0016 for v8 operator reconcile ([df6808b](https://github.com/andyconley/flow/commit/df6808bea7c485d79656c922812f3c237fb41eef))
* **adr:** narrow the ADR 0016 lead-change amendment to v8 ([34d4354](https://github.com/andyconley/flow/commit/34d4354e72f3b87484885701196d8e020e7610fa))
* **adr:** record chunk 2 assumptions and residuals in ADR 0016 ([a54925d](https://github.com/andyconley/flow/commit/a54925d1af881c3ae0d53758cf3ccd4a47876e20))
* choose operator-confirmed reconcile for chunk 2 ([b38989b](https://github.com/andyconley/flow/commit/b38989b479cddb74831c6c7b802f11c3fc9e1aea))
* define chartered delivery recovery chunk 2 ([ef55eb8](https://github.com/andyconley/flow/commit/ef55eb8a883f8124fdd4457cf3d12d972c847e7d))
* plan chartered delivery recovery chunk 2 ([87bb715](https://github.com/andyconley/flow/commit/87bb715511ed437c38eacdc61095c7e8c40b6f9f))
* record chunk 1b acceptance review and refinement evidence ([5124920](https://github.com/andyconley/flow/commit/5124920d065162220e7218f9f544ae146669d1c1))
* record chunk 1b validation and handoff ([2760098](https://github.com/andyconley/flow/commit/27600989037a3cf5d651109ab5e7514725f09734))
* record chunk 2 acceptance review ([8bf46c8](https://github.com/andyconley/flow/commit/8bf46c862b931ae8d9dfa8537c74cee39af477b2))
* record chunk 2 validation and handoff ([32ab015](https://github.com/andyconley/flow/commit/32ab015250a2ba440d068dab072eb76fd1e4f74c))

### Code Refactoring

* **ledger:** extract the resolution append shared by resolve_unknown ([a7f43e6](https://github.com/andyconley/flow/commit/a7f43e63cf289d70412079ba42769db01926e0c0))

### Tests

* **delivery:** an unknown manager call alone blocks a lead change ([abede3d](https://github.com/andyconley/flow/commit/abede3d4f6fbdec60821254414969f804eb6aaf8))
* **delivery:** check zero resends before the recovered status ([af223c0](https://github.com/andyconley/flow/commit/af223c04f00275060606b8f92e1db30d44c0b92d))
* **delivery:** cover the lead guard when no v8 attempt needs sealing ([d21a2d2](https://github.com/andyconley/flow/commit/d21a2d214cd6b84cda6a4995ab7c33270a845d66))
* **delivery:** recover boundaries (a), (c), and (e) after operator reconcile ([ef60915](https://github.com/andyconley/flow/commit/ef6091515a6dac2336301b19fa42932c3f68bfbd))
* resolve the MAF interpreter only from FLOW_MAF_PYTHON ([9155c4d](https://github.com/andyconley/flow/commit/9155c4dec7884b9e0cd5142bc5dcea2a2cd554af))

### Maintenance

* archive chartered delivery recovery chunk 1a ([79cbffb](https://github.com/andyconley/flow/commit/79cbffbab8c3fbffc037f1b5cc4d79f92d540177)), closes [#26](https://github.com/andyconley/flow/issues/26)
* archive chartered delivery recovery chunk 1b ([8c79953](https://github.com/andyconley/flow/commit/8c7995358e0f80690b0a7cfa1c5b2d5de5c6c498))
* archive chartered delivery recovery chunk 2 ([f9a7b19](https://github.com/andyconley/flow/commit/f9a7b1931ab0d174d7e2d410b236b025dcb6a935))
* backfill seven MAF run records ([014431a](https://github.com/andyconley/flow/commit/014431a6349b292b9324be994945e3b01e325a2f))
* open the chartered delivery recovery 1b run ([3db384d](https://github.com/andyconley/flow/commit/3db384d3db4582f33d52abd0a5ac0b92ef91a3f9))

## [0.34.1](https://github.com/andyconley/flow/compare/v0.34.0...v0.34.1) (2026-09-24)

### Bug Fixes

* **ledger:** release unconsumed v7 grants on pre-send failure ([661a9d9](https://github.com/andyconley/flow/commit/661a9d9b90122987d289ae7f512c5844cc4f985f))

### Maintenance

* archive v7 pre-send failure scout ([a61a520](https://github.com/andyconley/flow/commit/a61a520c4fbd54a6f3156d5bc63c1de097f36b8c))

## [0.34.0](https://github.com/andyconley/flow/compare/v0.33.0...v0.34.0) (2026-09-24)

### Features

* **contracts:** validate predecessors and the v8 receipt recovery block ([92756d0](https://github.com/andyconley/flow/commit/92756d0cd6d64a0de6387c7bc7923167ecfbc2c4))
* **gateway:** add seal_hook test seam and runtime_outcome_recorded event ([0c8d25c](https://github.com/andyconley/flow/commit/0c8d25c36629c01d7b11c80720a7420fe2f5da79))
* **gateway:** record v8 interruptions instead of sealing transport loss or unknown ([4a05beb](https://github.com/andyconley/flow/commit/4a05bebb57ccf3bb70ee6d2b8001131a96f669f9))
* **gateway:** recover chartered v8 attempts from the latest bound checkpoint ([d164106](https://github.com/andyconley/flow/commit/d16410608179217f3a0f6c2acd97beda95e5d1e5))
* **gateway:** route resume and recover by protocol with stable refusals ([4d3e5b6](https://github.com/andyconley/flow/commit/4d3e5b6347f61d16870c125a6084af4fb5a5f08e))
* **inspect:** report v8 recovery eligibility, blockers, predecessors, and sealed digest ([7de46ee](https://github.com/andyconley/flow/commit/7de46ee3af05ba33cd9e0933030c5cc5d421ba3b))
* **ledger:** add exclusive chartered recovery claim, grant release, and regrant ([72a8b3e](https://github.com/andyconley/flow/commit/72a8b3eba14043d05b81a88f080c1af88b26f71a))
* **ledger:** add v8 interruption and recovery tables and sealed receipt digest column ([cdfb6bf](https://github.com/andyconley/flow/commit/cdfb6bf7c86b983e2ec0f6a8a716b355e99f3c77))
* **recovery:** add pure recovery eligibility and evidence plan module ([7954471](https://github.com/andyconley/flow/commit/7954471f6021027e156bd8997bc0166578005d01))
* **runtime:** add pending-request restore mode to the delivery lead runner ([b69d1a1](https://github.com/andyconley/flow/commit/b69d1a1a008ed528762dc49c5ab0635d77ec11ad))

### Bug Fixes

* **recovery:** decide eligibility under the recovery lock and address review findings ([3a69f3f](https://github.com/andyconley/flow/commit/3a69f3f8ea4aeade42b5b1fa745dc79456363993))
* **recovery:** fence before gating, never test in seal mode, and pin the entry points ([f01ea35](https://github.com/andyconley/flow/commit/f01ea35b777e831e92ee70be6c67cfae35a41a4c))

### Documentation

* accept chunk 1a review ([880edda](https://github.com/andyconley/flow/commit/880eddaf592a32786020eaed85dca649d9de6fd7))
* **adr:** add ADR 0016 chartered v8 recovery ([27b68d5](https://github.com/andyconley/flow/commit/27b68d5b8652bb15264447a982dea56b5a3397ff))
* bring chunk 1a handoff up to the accepted review ([4bd0009](https://github.com/andyconley/flow/commit/4bd0009634c4a5a779cb2914e700afcdff7d4926))
* define and solution chartered delivery recovery ([3fa6711](https://github.com/andyconley/flow/commit/3fa67117a4eeb5dce7e80654c09c7908d5979a40))
* plan chartered delivery recovery ([e43c109](https://github.com/andyconley/flow/commit/e43c109562a1891e2e730d9d620e56a71b7e9a97))
* record chartered delivery recovery chunk 1a evidence ([0b47695](https://github.com/andyconley/flow/commit/0b476951a337d66d049d6006e93c605605d9a7e7))
* record chunk 1a acceptance review and its fixes ([38b15ac](https://github.com/andyconley/flow/commit/38b15ac822c71e745e8b251e09129aaf32edae9e))

### Code Refactoring

* **gateway:** extract chartered receipt builder and reply rebuild helpers ([85ae614](https://github.com/andyconley/flow/commit/85ae614102da77c695030fedee1a9c1430b1bc68))

### Tests

* **recovery:** pin tamper reasons, prove the seal-mode R2 limit, and record the grant-to-bind window ([c39d7fa](https://github.com/andyconley/flow/commit/c39d7fada76b481e74472aa24d58d8caab000108))
* **recovery:** pin the I1 scenario and each entry load inside main ([e5f06b7](https://github.com/andyconley/flow/commit/e5f06b7efce3b05bfbb8e96d5e1a48c0af728b01))

## [0.33.0](https://github.com/andyconley/flow/compare/v0.32.0...v0.33.0) (2026-09-23)

### Features

* add verifier output contract and harden evaluation checks ([9498562](https://github.com/andyconley/flow/commit/9498562780047873ee3a7d47f127d2b9229dceb6))
* define structured verifier contracts ([b358bca](https://github.com/andyconley/flow/commit/b358bca19e407b489b2d4f201d195dcc8cc4711f))
* enforce structured verifier handback ([83323b1](https://github.com/andyconley/flow/commit/83323b1f013e7307c87b544439cf7d8b295f0b3e))
* persist structured verifier evaluations ([b5614c7](https://github.com/andyconley/flow/commit/b5614c7669f9a2807e246b8f1e7eddadf2274e7b))

### Bug Fixes

* bind verifier contract, replay evaluation, and receipt recomputation ([09d3d32](https://github.com/andyconley/flow/commit/09d3d32d0a7e528e6aa18f841998d0b4c630d525))
* enforce verifier retry and receipt truth ([e1d183e](https://github.com/andyconley/flow/commit/e1d183e88e0887cfa9cde061ad75af9d7543614f))
* keep received verifier responses observable in ledger and adapter ([872abaa](https://github.com/andyconley/flow/commit/872abaa6e0cd5f13c1031ea95a80988311001387))
* keep v6 and v7 completed receipts off v8 verifier checks ([d513ff3](https://github.com/andyconley/flow/commit/d513ff3308769ac30e51dc6fdb02e09a117266b2))
* treat non-string verifier decision and severity as unusable ([134072a](https://github.com/andyconley/flow/commit/134072a58aa57d44f3ceb09d9606a8ec7929d637))

### Documentation

* define structured verifier contract ([fe59fce](https://github.com/andyconley/flow/commit/fe59fce9cc862ab8b732b9705b857c523373da0f))
* plan structured verifier implementation ([0168013](https://github.com/andyconley/flow/commit/0168013c86f26820a9a2595c95928a4b40ee2a15))
* record structured verifier acceptance review ([4f0076d](https://github.com/andyconley/flow/commit/4f0076d19236c6c4882fd5cb684e6e66e06ee5cf))
* record structured verifier handoff ([af95bdb](https://github.com/andyconley/flow/commit/af95bdbf7c01519ea4864cc3e50de4c81fd2142c))
* record structured verifier refinement handback ([2966d09](https://github.com/andyconley/flow/commit/2966d09a06b6bf80bf79d764d043fe5efbb735b8))
* record structured verifier review requesting refinement ([ea05d37](https://github.com/andyconley/flow/commit/ea05d37008c96f1ebf887453a806226726b700c6))
* refresh Magentic adoption status through protocol v8 ([e7de2d8](https://github.com/andyconley/flow/commit/e7de2d891768f7e0bedef72ed7e4b7d7171b73f8))

### Maintenance

* archive structured verifier contract run ([f78d184](https://github.com/andyconley/flow/commit/f78d184506e0382e2df5042255e12e460d44fdfb))
* mark structured verifier review accepted ([02f78c5](https://github.com/andyconley/flow/commit/02f78c51ec72082561f2fdee0560e954c50607cf))
* mark verifier implementation handback ready ([c95433b](https://github.com/andyconley/flow/commit/c95433bfcfab87c16ec98194c38a410fac760c31))

## [0.32.0](https://github.com/andyconley/flow/compare/v0.31.0...v0.32.0) (2026-09-23)

### Features

* add shaper delivery runtime contracts ([aecabc4](https://github.com/andyconley/flow/commit/aecabc44a724b48924bd8fbce9c4f4eeae370b80))

### Bug Fixes

* preserve approved delivery authority ([03d553d](https://github.com/andyconley/flow/commit/03d553d194c99a40457d42fd3ea8120d0ba77333))

### Documentation

* accept shaper delivery review ([d3952af](https://github.com/andyconley/flow/commit/d3952afe9cbcf91e383f62ab275fb6fc2ddbada2))
* add session handoff ([998d37f](https://github.com/andyconley/flow/commit/998d37f3de9f8a58e86733c90926723a0059d272))
* approve shaper delivery definition ([45350f9](https://github.com/andyconley/flow/commit/45350f92c56294fdf449d6a71d60f9d0f2e96aa5))
* approve shaper delivery solution ([eb65282](https://github.com/andyconley/flow/commit/eb65282d85dd9547f7f78438ef2a3a277a6980b3))
* archive shaper delivery contracts ([2ac667a](https://github.com/andyconley/flow/commit/2ac667a0026c1b7a26717731225f72f8df16dd9d))
* capture shaper delivery solution ([55432dd](https://github.com/andyconley/flow/commit/55432dd4317c24dd444cd0b78da20266955d6ee5))
* define shaper and delivery runtime contracts ([e7c3ab3](https://github.com/andyconley/flow/commit/e7c3ab358b7c86e785db485cb1d2af9ba6115c8a))
* normalize acceptance review formatting ([b9b0147](https://github.com/andyconley/flow/commit/b9b01471129cee183f522985e2d82e24668601fe))
* plan shaper delivery execution proof ([5727ab5](https://github.com/andyconley/flow/commit/5727ab57135e0c120dba925f71b6429c43fd5bc5))
* record shaper delivery handback ([c741a84](https://github.com/andyconley/flow/commit/c741a84da0b8a2a03571a9c629280ebfe01dcc4a))
* refine shaper delivery definition ([e0eac78](https://github.com/andyconley/flow/commit/e0eac787d94395003c928679811c2d0458dd4d4c))

## [0.31.0](https://github.com/andyconley/flow/compare/v0.30.0...v0.31.0) (2026-09-21)

### Features

* add private Flow Shaper MCP bridge ([da1daf5](https://github.com/andyconley/flow/commit/da1daf5757c0ca72379d9115165d058412c08851))

## [0.30.0](https://github.com/andyconley/flow/compare/v0.29.0...v0.30.0) (2026-09-21)

### Features

* add chartered delivery gateway ([1122544](https://github.com/andyconley/flow/commit/11225443a97eef8622ca6af18c583c88e6bf2977))
* add chartered execution contract v6 ([7c882b5](https://github.com/andyconley/flow/commit/7c882b5a41e2c665c598c952349721388fd2b8fc))
* add guarded Claude review provider ([c1416f6](https://github.com/andyconley/flow/commit/c1416f6349b07dfb6663cb401e0b1bf5ca637945))
* add guarded MAF mixed-provider execution ([971bba4](https://github.com/andyconley/flow/commit/971bba4452d7e988e77107f6b08b2e96991bd660))
* add guarded MAF multi-turn recovery ([131e268](https://github.com/andyconley/flow/commit/131e2683bd5f65a9788cf3b4c59fcee9af5a7212))
* add guarded stock Magentic delivery lead ([0392409](https://github.com/andyconley/flow/commit/0392409d180721e34b05205d685e02b17df3ab91))
* add supervised local MAF execution through Flow ([3503354](https://github.com/andyconley/flow/commit/35033546061a77be8dcf7e196140c01ce45eb4cb))
* allow chartered paid worker call limits ([c111780](https://github.com/andyconley/flow/commit/c1117804f12a7888df2b93ae60e8f73815e381d7))
* capture Claude edit events during bounded turns ([a35a76a](https://github.com/andyconley/flow/commit/a35a76ac53e7da2bd8636d73673a6c4c6ef4bb74))
* continue resolved MAF action through fenced epoch ([4ff6d08](https://github.com/andyconley/flow/commit/4ff6d08a8e57bee493db6098cd0fde2594910538))
* continue resolved Magentic actions through linked receipts ([be717b5](https://github.com/andyconley/flow/commit/be717b518f1b5df3578f695c246ed165451f1adb))
* recover supervised MAF attempts with Flow fencing ([acd8d1d](https://github.com/andyconley/flow/commit/acd8d1d6aab83201c5a1e1db07890feffbaa18bb))
* retain bounded Claude edit debug trace ([e7ca797](https://github.com/andyconley/flow/commit/e7ca797e2e5e562eae53568ae801bc778aed00d6))
* route chartered jobs through supervised MAF ([fc18d5d](https://github.com/andyconley/flow/commit/fc18d5d8c7b0db86646ea8cbb49e8245a189ce0a))

### Bug Fixes

* accept completed Claude turns regardless of count ([ea48326](https://github.com/andyconley/flow/commit/ea4832663b40ab0f773076981caf6e9b0a507336))
* accept manifest-linked job charter ([c7042b2](https://github.com/andyconley/flow/commit/c7042b29771303384008e581ee165c2517895abd))
* align Claude edit evidence with v5 result contract ([07a6123](https://github.com/andyconley/flow/commit/07a61233575ddc912d9defdfe600d47785896546))
* allow bounded Codex manager responses ([ab2c903](https://github.com/andyconley/flow/commit/ab2c90350d75ca49946271bba82547bb90f1469a))
* allow bounded Magentic manager output ([099f596](https://github.com/andyconley/flow/commit/099f596573bbea654d5380efeae07f54b040e400))
* bound Codex prompt writes within turn deadline ([f22237c](https://github.com/andyconley/flow/commit/f22237cd5ed33e9af6dada551da0df8538edec0f))
* classify bounded Claude CLI failures ([ac68f18](https://github.com/andyconley/flow/commit/ac68f18a444166ef86bdf067fc830cd09d197267))
* count local charter delegations toward safety cap ([c4799f8](https://github.com/andyconley/flow/commit/c4799f8638e8dd683df48d9db16b8647797a6b63))
* ground Magentic manager in verified execution facts ([eaa3fee](https://github.com/andyconley/flow/commit/eaa3fee4804a54bff4d93017d80a89127758036b))
* guard chartered manager and producer authority ([50e70ae](https://github.com/andyconley/flow/commit/50e70ae3742c0874f8d000cc2b9a2ba55e213dd8))
* preserve completed worker result on validation failure ([05f3f26](https://github.com/andyconley/flow/commit/05f3f267021bd8e6d130085e9c8eaebdd0a55754))
* reject symlinked charter scopes ([9c9d9d6](https://github.com/andyconley/flow/commit/9c9d9d6bf6659d7c21f794d5747fd5f725294d2c))
* resume Magentic after verified manager prompt failure ([a4ff566](https://github.com/andyconley/flow/commit/a4ff56696a0d39fe96a99c8f9adc000d073a8b76))
* retain configurable v5 paid worker allowance ([3fdbd45](https://github.com/andyconley/flow/commit/3fdbd45391ad198e589a68ea648ff731386a3db6))
* scope Magentic paid limits to attempts ([ec30b45](https://github.com/andyconley/flow/commit/ec30b45dc936f030b60ab2379c9de82ce76dd5c8))
* seal MAF continuation receipt evidence ([97e14d5](https://github.com/andyconley/flow/commit/97e14d5696c28198489de6d468f010113bbf2b87))
* verify MAF checkpoint bytes and runtime ([0bb718b](https://github.com/andyconley/flow/commit/0bb718b06f7bd7fe4c410b7a43e6ba8162b17a06))

### Documentation

* document chartered job launcher ([0295849](https://github.com/andyconley/flow/commit/029584931b7adca14847885acbf07ee93ea50325))

### Tests

* count chartered dispatch refusals ([3af945d](https://github.com/andyconley/flow/commit/3af945d01c90069ad25bff29e390e4dac3d84875))
* cover chartered Claude grant path ([49c7470](https://github.com/andyconley/flow/commit/49c74702aaf1fd8a6b982469012e0fb6d6a533ec))
* cover chartered gateway execution ([5f9c188](https://github.com/andyconley/flow/commit/5f9c18801b4242dd9945ee9a4dedff38bc7e01bf))
* cover chartered terminal receipt ([36feb0a](https://github.com/andyconley/flow/commit/36feb0a84ceb55694deea90ad740072f609457aa))
* cover chartered transport interruption honesty ([1600d57](https://github.com/andyconley/flow/commit/1600d57138a83eded7879bf81129fd5213c4f565))
* cover pinned MAF continuation readiness ([53da86d](https://github.com/andyconley/flow/commit/53da86de5925592f00cad95ffa90ccff43d93f62))
* reject chartered producer and source drift ([f3bedf8](https://github.com/andyconley/flow/commit/f3bedf8f053d4129a8c340e0f24e5fd4f8fc71a0))
* support package-style charter contract run ([86e3150](https://github.com/andyconley/flow/commit/86e3150fb20575629f237d62db9e16ca5889713d))
* use portable Python in chartered gateway fixture ([c247783](https://github.com/andyconley/flow/commit/c247783756eaf96dace617b34df4dc97a93cc334))

## [0.29.0](https://github.com/andyconley/flow/compare/v0.28.0...v0.29.0) (2026-09-14)

### Features

* **expertise:** add disabled local admission evaluator ([3e2921d](https://github.com/andyconley/flow/commit/3e2921dec7609ca2422f684640a78da04f1a8b44))
* **expertise:** enable advisory retrieval in Flow coordinators ([704b15a](https://github.com/andyconley/flow/commit/704b15a1fd941e1e17baa38e943512418527dcc0))

### Bug Fixes

* bind expertise scorer freeze and separate admission recall ([5dba489](https://github.com/andyconley/flow/commit/5dba489afebb6147fac0346102c475e7d2119b70))
* harden expertise admission evidence and local runtime ([89a3b05](https://github.com/andyconley/flow/commit/89a3b05e7386846e8ef78773c46476e416d42912))
* **release:** allow optional expertise model warning in clean runner ([6388ad1](https://github.com/andyconley/flow/commit/6388ad12e6a6f3c34cfb38eba81344f463ad0f5b))

### Tests

* **expertise:** retain evidence for clean release runners ([7e56008](https://github.com/andyconley/flow/commit/7e560087e6031cdadb4c6bc98a1386de7bcd4e23))

### Maintenance

* **flow:** archive role expertise release ([43fc26a](https://github.com/andyconley/flow/commit/43fc26adcad0d983a529c8029dde673df3faf795))

### Highlights

- Add evidence-backed expertise to architect, lead-developer, and test-engineer; product-manager and quality-reviewer remain base roles.


## [0.28.0](https://github.com/andyconley/flow/compare/v0.27.0...v0.28.0) (2026-09-10)

### Features

* **agents:** release three evidence-backed expertise roles ([efb73c8](https://github.com/andyconley/flow/commit/efb73c85d07dc4c091b104f558fa281db0c540ad))
* **expertise:** validate the teaches join at composition ([498d9b4](https://github.com/andyconley/flow/commit/498d9b4d9741deed36a5ad913a4cb2b9670ed31a))

### Bug Fixes

* **expertise:** enforce teaches contract ([210bdf7](https://github.com/andyconley/flow/commit/210bdf721f146a30f6030abc98a4c40238e8629c))

### Maintenance

* **flow:** record expertise archive state ([2712f5f](https://github.com/andyconley/flow/commit/2712f5f1fb7f3ecabbc0bbcb77cdf9cd33431208))

### Highlights

- Archive retrieval is now visible in public docs and generated release highlights.


## [0.27.0](https://github.com/andyconley/flow/compare/v0.26.0...v0.27.0) (2026-09-09)

### Features

* **expertise:** complete the teaches join ([9eb576e](https://github.com/andyconley/flow/commit/9eb576e601fbe4147ed7b0f3175b2838aca92942))
* **expertise:** compose role expertise into agents at sync time ([38d555b](https://github.com/andyconley/flow/commit/38d555b22227f01176aeb36190ba64b7bb7ccf5a))
* **expertise:** compose role expertise into agents at sync time ([42c7ed5](https://github.com/andyconley/flow/commit/42c7ed58194219222681282aa981b52291b7cb12))
* **release:** expose archive capability outcomes ([fadaac3](https://github.com/andyconley/flow/commit/fadaac396f3417fb942b425cfda5eeee74cc03f9))

### Documentation

* **adr:** author expertise entries as JSON-LD, owned per role ([3258a4b](https://github.com/andyconley/flow/commit/3258a4beeca80cae600b3b1fc743b1e4d333de07))
* **adr:** settle expertise serialization ([c965a8f](https://github.com/andyconley/flow/commit/c965a8fa3022d268022755443e1c3eea7637da74))
* **adr:** settle expertise serialization as Markdown with referenced sources ([19233a2](https://github.com/andyconley/flow/commit/19233a2241b63c8ed7850ef15ba02d566fea0830))
* **state:** record archive retrieval documentation ([f3b1ac1](https://github.com/andyconley/flow/commit/f3b1ac1272f052cba23ad62719fce1e940a561b1))
* **state:** record v0.26.0 release ([6c80e80](https://github.com/andyconley/flow/commit/6c80e8050d974b1939c8f0b7a7fe3d73a7f29dc3))

## [0.26.0](https://github.com/andyconley/flow/compare/v0.25.0...v0.26.0) (2026-09-08)

Archive final-source repair now registers the accepted final outcome as the
source used for generated evidence. This corrects source selection without
changing the retrieval and legacy-import capabilities delivered earlier.

### Features

* **agents:** add sourced expertise entries to three pilot roles ([f9993e0](https://github.com/andyconley/flow/commit/f9993e0b4ef8a8a96e419f99fcadf1781c991e68))
* **expertise:** add competency vocabulary for the pilot roles ([fc2985d](https://github.com/andyconley/flow/commit/fc2985d6f8778d5dbf9109c3d4f2798ae1771f46))
* **expertise:** add sufficiency entry to support-lead ([4233fad](https://github.com/andyconley/flow/commit/4233fad4456e4290c87467e5b95e2f03f6c05b0e))
* **expertise:** agent expertise entries for the three pilot roles ([7f306ff](https://github.com/andyconley/flow/commit/7f306ff343ebbab45a365c6d432c436cf3fedcdb))
* **model:** add session model advice ([62100b7](https://github.com/andyconley/flow/commit/62100b7d91912f38d345c665c0ff7e73b0f9fc0b))

### Bug Fixes

* **archive:** register final outcome source ([5528121](https://github.com/andyconley/flow/commit/552812136254f590b4bebcab163e0d92346bf482))

### Documentation

* **expertise:** add routine-ticket counter-test to the pilot validation ([82d4863](https://github.com/andyconley/flow/commit/82d4863782d05963706f94e375e22198169b5828))
* **expertise:** counter-test business-analyst and sre ([aa235c8](https://github.com/andyconley/flow/commit/aa235c8c8d144be72e80308e49e00ab9e565aacf))
* **expertise:** record two-arm validation of the support-lead pilot ([080ef11](https://github.com/andyconley/flow/commit/080ef114ec4fdbf71f670b4c9084c46284519c70))
* record model advice archive ([e7d23dd](https://github.com/andyconley/flow/commit/e7d23dd8c674cfad2638dea711591e2c231d48fe))

## [0.25.0](https://github.com/andyconley/flow/compare/v0.24.0...v0.25.0) (2026-09-07)

Reviewed legacy import adds an explicit human-confirmation path for older run
folders that lack canonical lifecycle closure evidence. It remains distinct
from canonical backfill and can be withdrawn independently.

### Features

* **archive:** add reviewed legacy import and withdrawal ([304102f](https://github.com/andyconley/flow/commit/304102f8286f63d0f5bf8b0f801df82b6b1bbc37))

## [0.24.0](https://github.com/andyconley/flow/compare/v0.23.0...v0.24.0) (2026-09-07)

Archive retrieval stages 1-5 add source-backed offline abstracts, canonical
backfill, disposable per-overlay SQLite projections, and bounded BM25 search
across the current overlay and its ancestors. Define and solution surface
retrieved evidence and require an observable disposition for genuine conflicts
and plausible but inapplicable precedent. Retrieval or enrichment failures stay
explicit while Flow and archive closure continue to work.

### Features

* **archive:** add bounded ancestor decision retrieval ([dd9e040](https://github.com/andyconley/flow/commit/dd9e040aca49135672339e5f2ff0446bcf526f77))
* **archive:** deliver bounded ancestor decision retrieval ([c26a89e](https://github.com/andyconley/flow/commit/c26a89e84cedb76ac34a7046b8681ae7f0d28876))

### Bug Fixes

* **archive:** preserve closure and authority through retrieval failures ([ea92460](https://github.com/andyconley/flow/commit/ea92460baca4851fc997eea7a179d5a12bc3eefc))
* **archive:** preserve evidence provenance and query boundaries ([2268e4a](https://github.com/andyconley/flow/commit/2268e4a177096cf1c764a5765307aa4650cd49ee))

### Documentation

* **archive:** record implementation validation ([7c8f340](https://github.com/andyconley/flow/commit/7c8f3404bf9366d7f48c56a8f0c8520880cf8f8c))
* **backlog:** record archive closeout capability gaps ([56cf3d4](https://github.com/andyconley/flow/commit/56cf3d49e55fc3f93fc1a2a6c2635d0e2d6bf7e9))

### Maintenance

* **flow:** archive agent web access policy [skip ci] ([7b6f9d6](https://github.com/andyconley/flow/commit/7b6f9d615607e70e784b83e976be04ee13695313))

## [0.23.0](https://github.com/andyconley/flow/compare/v0.22.0...v0.23.0) (2026-09-02)

### Features

* **agents:** add semantic web research policy ([95968e9](https://github.com/andyconley/flow/commit/95968e9cea6061d3d9004b1bfcab675470536284))

### Tests

* **release:** stabilize disposable git fixtures ([b4153ba](https://github.com/andyconley/flow/commit/b4153ba63170b27fa4ac8f70aefd6d09572bd360))

### Maintenance

* **release:** record v0.22.0 verification [skip ci] ([65da447](https://github.com/andyconley/flow/commit/65da447290c0ae0e475433cb251f9646873711c3))

## [0.22.0](https://github.com/andyconley/flow/compare/v0.21.0...v0.22.0) (2026-09-02)

### Features

* **release:** add validated release planning contracts ([f8fd9d5](https://github.com/andyconley/flow/commit/f8fd9d521edab6b838986659bcde4ad38bccb3b4))
* **release:** validate candidate and published artifacts ([83918bc](https://github.com/andyconley/flow/commit/83918bc40cac0b49f37810022152d294fe0ea2b9))

### Bug Fixes

* **release:** classify isolated doctor warnings ([7776703](https://github.com/andyconley/flow/commit/777670320a65ec713947bea7ca043d3321b5cee0))
* **release:** close validation review gaps ([298cca2](https://github.com/andyconley/flow/commit/298cca27063251814f44bf2178fb9c2c156ecdd3))
* **release:** contain uploaded validation logs ([ebdaf02](https://github.com/andyconley/flow/commit/ebdaf02bb62d99eff7f83edd6e7745f33be532df))
* **release:** isolate candidate test environment ([e05178b](https://github.com/andyconley/flow/commit/e05178b78420db53c3f7431448e1d188cc958441))
* **release:** preserve canonical preview URL ([cad5129](https://github.com/andyconley/flow/commit/cad51290fd22735a46e73da901f0314d70558515))
* **release:** seed candidate overlay for doctor ([96eeb76](https://github.com/andyconley/flow/commit/96eeb7650329e1164909283f344a0f83962243c3))
* **release:** stabilize preview note links ([02a8254](https://github.com/andyconley/flow/commit/02a8254a3d0e2d96bc33c373ae9ff5de98bb7ebb))

### Documentation

* **release:** document release gate operations ([cf00921](https://github.com/andyconley/flow/commit/cf0092122534f027aae7791322c1e187d27345fc))

### Tests

* **release:** cover prior tag drift ([8719b8b](https://github.com/andyconley/flow/commit/8719b8b390cf591519d5e8c8a2920c90d65fbb35))

### Continuous Integration

* **release:** gate publication on candidate evidence ([0393e46](https://github.com/andyconley/flow/commit/0393e469cc1c15d780bcb2e3cd5599b24d109e9d))

### Maintenance

* **flow:** record release gate reviews ([5b62eca](https://github.com/andyconley/flow/commit/5b62ecab14353b15851296d2151c06dcbaf899ec))
* **flow:** record release validation gate run ([e61c74d](https://github.com/andyconley/flow/commit/e61c74d15df5a06e5942a7166f2251ac7b697703))
* **release:** record v0.21.0 verification ([2f48aad](https://github.com/andyconley/flow/commit/2f48aad0c5c147867534a750355973c6ee11ac66))

## [0.21.0](https://github.com/andyconley/flow/compare/v0.20.2...v0.21.0) (2026-09-01)

### Features

* **orchestration:** enforce safe run contracts ([c706079](https://github.com/andyconley/flow/commit/c706079c11edfe4770785af6557d26c3eff099d0))

### Documentation

* **standards:** define orchestration safety ([1074b38](https://github.com/andyconley/flow/commit/1074b38d009b0934defcda27742e1190dc42d51d))

### Maintenance

* **flow:** record orchestration safety run ([c1577f4](https://github.com/andyconley/flow/commit/c1577f45a219133284f11f05662417965da2572d))

## [0.20.2](https://github.com/andyconley/flow/compare/v0.20.1...v0.20.2) (2026-08-29)

### Documentation

* promote plan-claims-carry-no-evidence-burden to the backlog ([b9aef29](https://github.com/andyconley/flow/commit/b9aef296d2988b8f73f0150a0ae1c95509a2fb67))

## [0.20.1](https://github.com/andyconley/flow/compare/v0.20.0...v0.20.1) (2026-08-25)

### Documentation

* promote three repeat capability gaps to Deferred / Watch ([0da4ae0](https://github.com/andyconley/flow/commit/0da4ae016badb9fd21673e20bf0398d7c3aee9e6))

## [0.20.0](https://github.com/andyconley/flow/compare/v0.19.2...v0.20.0) (2026-08-24)

### Features

* add c-lite workflow run enforcement ([7e97f75](https://github.com/andyconley/flow/commit/7e97f75b42716d5732ffc702a35aa9573b29809d))
* add project adoption runtime inventory ([afbe7df](https://github.com/andyconley/flow/commit/afbe7dfe2904674b244d6c78be9ace613069412e))
* add runtime adapter smoke checks ([f9594e0](https://github.com/andyconley/flow/commit/f9594e04b96d9db548a6def1647c4795b569bed7))
* add structured support diagnostics ([2164a86](https://github.com/andyconley/flow/commit/2164a86a2fc02c358d01eb51b99a16f241696b03))
* add telemetry freshness diagnostics ([a6b8c9b](https://github.com/andyconley/flow/commit/a6b8c9b5e6be766fc7f09da6913b6fbaca30437e))

### Bug Fixes

* classify support diagnostic edge cases ([69957b6](https://github.com/andyconley/flow/commit/69957b6517451431ec824a03ff53780cf699cbd1))
* neutralize project scaffold memory guidance ([e0795d8](https://github.com/andyconley/flow/commit/e0795d8da837ad861959978fba2f14c7202b52b5))

### Documentation

* close runtime neutrality backlog item ([1615ea2](https://github.com/andyconley/flow/commit/1615ea2528f45329d2ff0406e3bf3e3b82ab0c6b))

## [0.19.2](https://github.com/andyconley/flow/compare/v0.19.1...v0.19.2) (2026-08-23)

### Documentation

* **backlog:** promote five repeating capability gaps ([#15](https://github.com/andyconley/flow/issues/15)) ([0f16964](https://github.com/andyconley/flow/commit/0f169648843f8329e11c216650c2c20d8d827269))

## [0.19.1](https://github.com/andyconley/flow/compare/v0.19.0...v0.19.1) (2026-08-23)

### Bug Fixes

* **audit:** say when --scaffold names the project's own tree ([#14](https://github.com/andyconley/flow/issues/14)) ([53e6279](https://github.com/andyconley/flow/commit/53e627941cb38f13114c6d805852c3d5eb9e8cc3))

## [0.19.0](https://github.com/andyconley/flow/compare/v0.18.0...v0.19.0) (2026-08-23)

### ⚠ BREAKING CHANGES

* **project:** `flow refresh project` now exits 1 in all forms. Use `flow
setup project` for missing core files and `flow project audit` / `flow
project migrate` for framework copies a project is still carrying.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>

* fix: close the findings from review of the drift guards

The one defect. `sites` was built before `drifted_blocked` was computed, so
every declaring site of a drifted file went into the edit plan. A file with
two sites where one resolves and one does not was correctly refused for
deletion *and* had its resolvable site cut anyway — leaving a file on disk
the manifest no longer declares, which is the inconsistency the block exists
to prevent, reached from the other side.

Reproduced before fixing: `drifted_blocked=['commands/flow-plan.md']`,
`would delete file: False`, `manifest edits:
['claude.commands.flow-plan.source']`. The unresolvable site came from a
trailing comment on a `name =` line, which `_NAME_RE` will not match — a
hand-annotated manifest is exactly the artifact the text-surgery design
exists to protect.

The edits are now planned twice. Blocking cannot be known until after the
first pass and the edits must exclude blocked sites, so no single-pass
ordering works. Two tests: the manifest is byte-identical for a blocked
file, and the second pass still cuts the declarations of the drifted files
that are being removed. The latter exists because the first mutation round
found nothing covering it.

Four text corrections, all of them shipping surfaces:

- `migrate --help` said drifted files are never removed, directly above the
  `--drifted` flag.
- The `refresh` subparser's help still described the behaviour it no longer
  has, in three places.
- The CLI reference's roll-forward sequence told the reader to run a command
  that now exits 1.
- `resolve_roots`'s docstring claimed a shared contract with `audit` that
  does not exist — `cmd_audit` resolves its own roots and the two now differ
  deliberately.

Also narrows the `samefile` docstring, which claimed coverage it does not
have, and drops a doubled word from doctor's drift line.

Deferred and recorded in the run's findings: the audit-side overlap notice
the plan called for, and a payload asymmetry where `applied.deleted` can
include files absent from `delete`.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>

### Features

* **project:** make overlay drift visible, give it an exit, and guard the destructive paths ([#13](https://github.com/andyconley/flow/issues/13)) ([a5f78c5](https://github.com/andyconley/flow/commit/a5f78c5488c4c419e61d2ee5b4e3679b5e53c428))

## [0.18.0](https://github.com/andyconley/flow/compare/v0.17.0...v0.18.0) (2026-08-21)

### Features

* **cli:** add project `[[replaces]]` wiring and verify it in doctor ([#12](https://github.com/andyconley/flow/issues/12)) ([9dbfcdd](https://github.com/andyconley/flow/commit/9dbfcdd675b655307aaf9aa7e0fa5047f8cba320))

## [0.17.0](https://github.com/andyconley/flow/compare/v0.16.0...v0.17.0) (2026-08-21)

### Features

* **cli:** thin the project scaffold at creation and retire `refresh project --all` ([#11](https://github.com/andyconley/flow/issues/11)) ([9b18e36](https://github.com/andyconley/flow/commit/9b18e3667cce3464e5abc910283e1639dfbe0c92))

## [0.16.0](https://github.com/andyconley/flow/compare/v0.15.0...v0.16.0) (2026-08-21)

### ⚠ BREAKING CHANGES

* **cli:** `flow sync claude` and `flow sync codex` now require `--user`
and exit 1 without it. Project-level runtime adapters are no longer generated;
run `flow project migrate` to remove the ones an earlier sync left behind.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>

* fix(cli): close the defects review found in the migration path

Nine findings from acceptance and path-safety review, plus one I hit probing
by hand. Two would have bricked a repo.

**The validating round-trip used the lossy fallback parser.** `plan_migration`
reads the manifest through `read_toml`, which prefers tomllib, but the
post-rewrite check called `parse_simple_toml` directly — and that raises on
floats, arrays, and inline comments. An ordinary manifest containing
`timeout = 1.5` therefore planned cleanly and then crashed the apply path
*after* the handler strip and the adapter deletion had run, identically on
every retry, leaving the repo permanently adapter-less with an unedited
manifest. `flowtoml.loads` now exists for callers holding text, and the check
runs at plan time too, so the failure surfaces in the dry run.

**The dry run showed two of the five steps.** Adapter removal and the handler
strip were invisible, and `is_noop` ignored them — so a project whose overlay
files all landed in `differs` but which still had a full generated adapter tree
was told "nothing to migrate", contradicting both `flow sync` and `flow doctor`,
which send people here to remove exactly that.

**A managed-manifest path could escape the repo.** `root / entry["path"]`
discards the left operand when the right is absolute, so an entry of
`/etc/passwd` — or `../../x` — resolved outside the root and `sync_outputs`
would unlink it. Both readers now refuse anything that does not resolve inside
the root. Pre-existing in `sync_target`; it matters now because migration is
the delete path.

Also: two `[[agents]]` sharing a `name` collapse to one dotted site, which is
now refused while planning rather than aborted after two destructive steps; the
no-op branch skipped the unresolved-sites report; a line like `["c", "d"]`
inside a multi-line array matched the table-header regex and truncated the
enclosing block; the backup listing was written to `MANIFEST.txt` at the top of
the backup, so a repo owning that filename had it saved and then overwritten;
`write_atomic` replaced a symlinked `settings.json` instead of writing through
it; the backup count restated that the loop ran rather than checking the
filesystem; and `--at` and `--root` were unvalidated.

Finally, every generated adapter still carried "Edit `.flow/<source>` and rerun
`flow sync codex`" — both halves wrong after the retirement. Same for
bootstrap's and `setup project`'s next-step text.

Twenty-five mutations now caught across the slice; the four that survived a
first run got tests written for them rather than a clean report.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>

### Features

* **cli:** add `flow project migrate` and retire project-level sync ([#10](https://github.com/andyconley/flow/issues/10)) ([efb4e69](https://github.com/andyconley/flow/commit/efb4e69791e1dfaadeb7289cd4a14bf72fbe5128))

## [0.15.0](https://github.com/andyconley/flow/compare/v0.14.0...v0.15.0) (2026-08-21)

### Features

* **cli:** add `flow project audit` ([#9](https://github.com/andyconley/flow/issues/9)) ([e96b661](https://github.com/andyconley/flow/commit/e96b661c7fbdbee6da46454418037a6edc8f3b2d))

## [0.14.0](https://github.com/andyconley/flow/compare/v0.13.2...v0.14.0) (2026-08-20)

### Features

* **cli:** give capability gaps a destination and a way back out ([a4c1abe](https://github.com/andyconley/flow/commit/a4c1abe8e0ff7b795876c8f8c89c94ef7c488052))
* **standards:** finish evidence.md with where proof was collected and whether it could have failed ([de0497f](https://github.com/andyconley/flow/commit/de0497f5f1eeb52543f3134572c5eb02d87e1434))
* **standards:** require an evidence inventory in briefs and record provider failure ([fdbf6e6](https://github.com/andyconley/flow/commit/fdbf6e62b976f81e7a6d50cff7075a9e57dcacfe))
* **templates:** add a symptom-first runbook template and wire it to three callers ([84f609d](https://github.com/andyconley/flow/commit/84f609d72ed5a1d1a1252325c218c168ab443352))

### Bug Fixes

* **cli:** keep gap provenance out of the public backlog and harden promote ([c4c8b47](https://github.com/andyconley/flow/commit/c4c8b4751ccb5e04894343f650289fceedaa8fd8))
* **standards:** make the new evidence sections capable of failing their own test ([6505086](https://github.com/andyconley/flow/commit/65050867981c82803cdf45d01ccd06079686e06f))
* **tests:** give the interactive refresh test the fake home it needs ([940f020](https://github.com/andyconley/flow/commit/940f020e63f02759c56e80a5ecdaad89927a3292)), closes [#8](https://github.com/andyconley/flow/issues/8)

## [0.13.2](https://github.com/andyconley/flow/compare/v0.13.1...v0.13.2) (2026-08-19)

### Bug Fixes

* **doctor:** stop reporting flow's own home as a project overlay ([39149c8](https://github.com/andyconley/flow/commit/39149c8587081db3f02c05a4ad7516cd290ee063))

## [0.13.1](https://github.com/andyconley/flow/compare/v0.13.0...v0.13.1) (2026-08-19)

### Bug Fixes

* **release:** pin conventionalcommits preset to a renderable major ([15344d8](https://github.com/andyconley/flow/commit/15344d80c27ae122a03362a32b1334195d49793a))

### Documentation

* **changelog:** restore the notes 0.12.0 and 0.13.0 never got ([dc02abe](https://github.com/andyconley/flow/commit/dc02abe32aafebdfe0d69bffc3b3ef9fd2479543))

### Continuous Integration

* **release:** fail the build when a release describes nothing ([c499a22](https://github.com/andyconley/flow/commit/c499a2220c7fb2349af56ded1dbc0f8135a0f1c3))

## [0.13.0](https://github.com/andyconley/flow/compare/v0.12.0...v0.13.0) (2026-08-19)

### Features

* **cli:** wire flow plugin-usage snapshot and show ([6b5c116](https://github.com/andyconley/flow/commit/6b5c116711ad6cfd3cd5de55e0ceeb7a8e9418b9))
* **doctor:** render the usage section ([024dbe3](https://github.com/andyconley/flow/commit/024dbe3c100af670ef90c6e79ec20921fc58ef3c))
* **harvest:** sample usage counters as a backstop ([d2c3d60](https://github.com/andyconley/flow/commit/d2c3d60984bcce8ac2c036a7ee05a36025fd6abf))
* **hooks:** observe usage counters on SessionStart ([74c0a49](https://github.com/andyconley/flow/commit/74c0a49d4c65c6fe60d4f1eaea2acd26eb410cfc))
* **plugin-usage:** add reader for Claude's on-disk configuration ([918505f](https://github.com/andyconley/flow/commit/918505f0bc6d54aa2f659dc434cd8017ec25e07e))
* **plugin-usage:** add usage history capture and the doctor read model ([3ec1b1f](https://github.com/andyconley/flow/commit/3ec1b1fa47510e10f336dec7167d664d1bff042e))
* **store:** add migration 6 for plugin and skill usage observations ([a3ea411](https://github.com/andyconley/flow/commit/a3ea411f6c19347fbd09b8facfed871ae1bec8ae))
* **store:** declare plugin_usage_counters capability ([097b15a](https://github.com/andyconley/flow/commit/097b15ad2febe489ddcf60d12c74232ed87fd407))

### Bug Fixes

* **plugin-usage:** close review findings on misleading output ([ae136da](https://github.com/andyconley/flow/commit/ae136da402bcb339b017d50db8d9787f1f1f0318))

### Documentation

* **plugin-usage:** reference sections, design record, and README note ([bbe0e96](https://github.com/andyconley/flow/commit/bbe0e963dc1cb33b0124256b6b42ccf5d35938d2))

### Tests

* **plugin-usage:** prove the write path, read model, and rendering ([8617eb9](https://github.com/andyconley/flow/commit/8617eb9f4bcddf45ca1ff2d9bb3dda2f48c0ea2f))

## [0.12.0](https://github.com/andyconley/flow/compare/v0.11.1...v0.12.0) (2026-08-17)

### Features

* **baseline:** estimate the always-on token floor from turn-1 cache reads ([498113d](https://github.com/andyconley/flow/commit/498113d94c9599f2501255dd4df79e7b4fd3ef4c))
* **cost:** add flow cost baseline ([a94ba73](https://github.com/andyconley/flow/commit/a94ba73d6bc7e8ccf284f797964b12f8e709e923))

### Bug Fixes

* **baseline:** detect changes within a series, not across grouped rows ([7a4be49](https://github.com/andyconley/flow/commit/7a4be49d127a7cdb6c38d3df34c960f5147046f6))

### Documentation

* record the cost baseline design and reference ([90e8d8d](https://github.com/andyconley/flow/commit/90e8d8d6af0e3326055c60dc932929787b057fc1))

### Tests

* **baseline:** cover the population rules and the detection floor ([b1ef862](https://github.com/andyconley/flow/commit/b1ef862695ffb5b821e04d54df42bac2cca9b729))

### Continuous Integration

* use current release workflow actions [skip ci] ([3329ded](https://github.com/andyconley/flow/commit/3329ded3975908be3c46bae1b4266b1c6849dfca))

### Maintenance

* **data:** declare compact_boundary capability per harness ([fabfd1f](https://github.com/andyconley/flow/commit/fabfd1f78a59a1bc3b96c1782ea1eebf54af1672))
* **release:** clean changelog carryover [skip ci] ([6209d80](https://github.com/andyconley/flow/commit/6209d80e8a1a1544c11f37051feda50635dfe9d0))
* **release:** fix changelog commit link [skip ci] ([74dd850](https://github.com/andyconley/flow/commit/74dd85063fb29defc8413ac3edbd9b940ad2c93f))

## [0.11.1](https://github.com/andyconley/flow/compare/v0.11.0...v0.11.1) (2026-08-16)

### Documentation

- clarify release-impacting documentation ([cc16fcf](https://github.com/andyconley/flow/commit/cc16fcf125016d475b2b1d96129016dbde359b3d))

## [0.11.0] — 2026-08-16

The definition and overlay-refresh release. Flow now has a real front door for
early scope work, and project refresh no longer assumes every repo wants a
project-local copy of the whole framework.

The important product change is `/flow-define`: discovery, research,
adversarial review, and approved requirements now have a first-class stage
before `/flow-solution` or `/flow-plan`. That gives product, architecture, and
business-analysis roles a place to turn an idea or capability into agreed
requirements before implementation planning starts.

The operational fix is narrower but just as important. `flow refresh project`
used to copy every missing file from the framework scaffold. In repos that
intentionally rely on the user-level install for commands and agents, that
backfilled inert duplicate framework files and created future drift. Refresh is
now conservative by default: it adds missing overlay core files and registered
local sources, reports same-name files whose content differs, and leaves those
files alone unless the user chooses an interactive update. The old broad
backfill remains available through `flow refresh project --all`.

### Added

- **`/flow-define`** — a definition stage for early feature or architectural
  capability work. It covers discovery, research, adversarial questioning, and
  approved requirements before planning or solutioning.
- **Definition artifacts and guidance** — templates and standards for
  requirements, research notes, adversarial review, and definition-stage
  evidence.
- **Community health files** — MIT license metadata, contribution guidance,
  security policy, issue templates, and pull request template.

### Changed

- **`flow refresh project` is conservative by default.** It repairs overlay
  core files and registered local sources without importing every framework
  command, agent, standard, template, and project starter file.
- **`flow refresh project --interactive` reports and prompts on update
  candidates.** Existing same-name files whose content differs from the
  framework are not overwritten in normal runs.
- **`flow refresh project --all` keeps the old broad backfill path** for repos
  that intentionally want a full project-local framework scaffold.
- **`flow bootstrap` treats framework directories as optional.** Missing
  `commands/`, `agents/`, `standards/`, `project/`, and `templates/` no longer
  fail bootstrap when the overlay core is present.
- **README, CLI reference, help, and backlog docs now match the current
  install/update and overlay model.**

### Fixed

- **Usage-store setup recovers from partial migration state** instead of
  leaving a develop install unable to repair the local usage database.
- **Project refresh no longer creates duplicate inert framework content** in
  overlays whose manifests intentionally declare no project-local commands or
  agents.

## [0.10.0] — 2026-08-15

The measurement release. `flow cost` could say which sessions need attention
right now. It could not say whether anything you changed was working, and three
of its inputs were lossy in ways no surface disclosed.

The largest of those was not a rounding error. A streamed Claude response is
written as several transcript lines sharing one request id, and only the last
carries the final `output_tokens`; the collector kept the first. Measured
against the Anthropic console, that recovered 67% of output — and the intuitive
fix, summing the group, triple-counts one request's inputs and overshoots by
51%. The rule that is actually right is asymmetric: inputs from any line,
output from the maximum.

Two of the defects behind this release were invisible by construction rather
than merely unnoticed. A corrected raw payload did not mark its normalized row
stale, so the fix reached the store and stopped one layer short of every view
that reads it — raw held 31.90M output tokens against 28.13M normalized, both
tables internally consistent, nothing reporting the gap. And the Codex capacity
gauge rendered a percentage without the expiry it had stored all along, so a
six-day-old reading described the present with a straight face. Both are the
same shape: a number that is locally true and globally misleading, with no
mechanism that would ever say so.

So the theme is disclosure. `trend` shows whether efficiency is moving.
Context windows resolve at read time and say which of four sources produced
each one, with an honest blank where none did. Coverage gaps are labelled
instead of truncated. Compactions are split by trigger and never summed,
because a deliberate `/compact` and hitting the ceiling are opposite signals.
An expired gauge is absent rather than dimmed.

Recovering the capture fixes on transcripts already on disk takes one
`flow harvest claude --rescan` followed by `flow normalize`. On the corpus this
was built against that recovered 14.4% of output tokens and 29 compaction
events. Transcripts already pruned from disk keep their partial counts — 1.0%
of stored turns, and no re-read can reach them.

### Added

- **`flow cost trend`** — efficiency per time bucket, the view that answers "is
  my session hygiene actually working." Every other `cost` view reports a
  level; this reports the shape of the levels over time. One row per bucket
  *and* harness (`--bucket day|week`, `--harness claude|codex`): main-agent
  turns, distinct sessions, context per turn, input:output, weighted tokens per
  1,000 output, subagent share, and compaction events split by trigger with the
  median context at manual cuts.

  `wt/1k out` is the headline. It collapses the input classes by billing
  multiplier and divides by output, which is what makes it an efficiency
  number — raw daily burn conflates working less with working leaner. The
  multipliers live in `data/token_weights.json`, so a pricing change is a data
  edit rather than a release.

  Weighted columns are blank for Codex, never zero. The weights are Anthropic
  cache multipliers, Codex reports no cache writes at all, and its cache-read
  semantics differ — the same arithmetic would not mean the same thing.

  Coverage is labelled rather than silently truncated: a window reaching before
  a harness's earliest harvested turn says so, because absent buckets and empty
  buckets are different facts and hiding the difference turns a coverage gap
  into a false trend.

  Buckets follow the **local** calendar. Stored timestamps are UTC and every
  window comparison stays UTC, but a bucket is a label on a human day —
  bucketing by UTC split an evening across two rows and moved 7% of a week's
  turns off the day they happened. Weeks are keyed by their Monday's date
  rather than a week number, since `%W` counts weeks within a calendar year and
  would split a week spanning New Year into two partial buckets.

- **Context windows resolve at read time**, from `data/model_context_windows.json`
  and from the transcript. `turn_norm.context_window` is NULL for every Claude
  turn and deliberately stays that way — that column means "the harness
  reported this," and filling it with a lookup would destroy the
  measured-versus-inferred distinction the `~` marker depends on.

  Best source first: the statusline's exact record; then `preTokens` at an
  **auto** compaction in that same session, which fires at the ceiling and so
  observes what the session actually held; then the model table, marked `~`;
  then nothing. The compaction signal is scoped to its own session and never
  generalised to the model — every model that has auto-compacted also runs in
  200K sessions constantly, so a model-wide rule would divide all of those
  percentages by five.

  A model absent from the table now reports `?` and no recommendation instead
  of assuming 200K. An honest blank beats a confident wrong number in a tool
  whose purpose is measurement, and it is the signal that the file needs an
  entry.

- **`flow cost active` shows subagent share** per session. `ctx` and `carry`
  measure the main thread only, so work moved into subagents leaves both
  looking better without costing less. Subagent share moved 4.8% → 12.9% over a
  window in which main-agent context fell 41%; a metric that improves when work
  is *moved* eventually gets optimised the wrong way, so the two are shown
  together.

- **`flow harvest claude --rescan`, with `--since`, `--session`, and
  `--dry-run`.** A plain harvest only reads what is new, so a collector
  improvement never reaches transcripts already on disk. `--rescan` re-reads
  them. It supersedes `--backfill`, whose name described only the first thing
  it ever did; `--backfill` still works and is hidden from help.

  Rescanning the whole corpus re-reads every recorded transcript, so the
  filters exist to rehearse it on a slice first. A filter resolves to whole
  sessions rather than to literal file matches — the watermark is per file but
  the derived title state is per session, and replaying only some of a
  session's files while resetting all of its state leaves the un-replayed
  files' titles unrecoverable.

  Follow a rescan with `flow normalize`; the command says so.

- **`turn_norm.cache_write_1h_tokens` / `cache_write_5m_tokens`** (schema v5).
  Claude's `usage.cache_creation` carries the cache-TTL breakdown, which sums
  exactly to `cache_creation_input_tokens` across 20,587 real turns. The
  halves bill 60% apart — 2.0x base input for 1h, 1.25x for 5m — so one
  collapsed column makes the write component of any cost estimate off by up to
  that much, and writes are about a quarter of the bill. `cache_write_tokens`
  stays the total; no consumer changes. Codex leaves both NULL. No re-harvest:
  the fields were always in the raw payload, just unread.

  One real turn out of 29,592 violates the sum, and it is the harness's own
  inconsistency rather than an extraction bug: on a fallback turn (two entries
  in `usage.iterations`, a model switch mid-turn) the top-level
  `cache_creation_input_tokens` reflects the second iteration while
  `cache_creation` reflects the first.

- **`compact_boundary` events are captured** into `agent_activity_raw`, beside
  Codex's `sub_agent_activity`. They are Claude's only explicit record of
  context management and were dropped entirely. The payload is stored verbatim
  because `compactMetadata.trigger` separates a deliberate `/compact` from
  hitting the ceiling — opposite signals about a session's health that a
  single tally would destroy. Recovered 29 events from the local corpus
  (18 manual, 11 auto) on the first rescan.

### Fixed

- **The Codex capacity gauge had no expiry.** `flow cost summary --days 7`
  reported `10080m window 96.0%` on 2026-08-15 from a reading taken 2026-08-09
  that expired 97 minutes after the run — still literally true when taken,
  wholly misleading when shown. The capacity window is 10,080 minutes, exactly
  the length of the default summary window, so a reading anywhere in range can
  describe a period with almost no overlap with the present.

  `resets_at` was stored all along and never rendered. The gauge now shows it
  beside `as of`, and drops each field once its own reset time passes — an
  expired gauge is absent, not dimmed. Primary and secondary expire
  independently, since neither name reliably means "the short window." A
  reading sampled more than halfway through its own window is still shown, with
  a note.

  `scaffolds/default/commands/flow-plan.md` told the agent to report that line
  "verbatim — no interpretation." For a field carrying its own expiry, verbatim
  is the wrong contract, and that instruction is what produced the misleading
  report. It now requires the expiry alongside, and silence when the line is
  absent.

- **Claude turns stored a streamed response's *partial* output token count.**
  A single API response is written as several assistant JSONL lines sharing
  one `requestId`. Every input field repeats byte-identically; `output_tokens`
  does not — it grows as the response streams and is final only on the line
  carrying `stop_reason`. A real group reads [4, 4, 4, 4, 4, 487].

  `INSERT OR IGNORE` kept the first line, so that turn was stored as 4 output
  tokens. Measured against the Anthropic console for the same account and
  period, first-wins recovered 67% of output. Replaced with an upsert guarded
  on the output count: inputs from any line, output from the maximum. Summing
  the group is the intuitive fix and is wrong — it triple-counts one request's
  inputs and overshoots output by 51%.

  `max` over `last` (they differ by 2 tokens across the whole corpus) because
  it is order-independent, so replaying a file cannot corrupt a row. `ts` and
  `turn_seq` keep the first line's values, so a response that finishes after
  midnight does not migrate across a day boundary on re-harvest.

  Recovering this on already-harvested transcripts needs one
  `flow harvest claude --rescan` followed by `flow normalize`. On the corpus
  this was built against that recovered 14.8% of output tokens. Transcripts
  already pruned from disk cannot be reached — 298 of 29,437 stored turns
  (1.0%) keep their partial counts permanently.

- **A corrected turn did not reach the normalized layer.** `normalize_all`
  selects stale rows by `norm_version` alone, and nothing marked a `turn_norm`
  row stale when its `turn_raw` payload changed underneath it — until the
  upsert existed, a payload never could. Since `flow cost active` harvests and
  then normalizes, a turn stored mid-stream got stamped current and kept its
  partial count forever, with both tables self-consistent and nothing
  reporting it. Found on the real corpus, where raw held 31.90M output tokens
  against 28.13M normalized.

- **`--dry-run` wrote.** It ran `ensure_store` before the dry-run branch, so a
  rehearsal applied pending schema migrations and re-seeded capabilities while
  printing "nothing written". It now returns first and opens the store
  read-only. It was also gated on `~/.claude/projects/` existing, so it
  reported "no sessions found" with a full store to describe.

- **`docs/cli-reference.md` covers all twelve subcommands.** It documented
  eight and was two releases behind: the entire v0.8.0 usage-tracking surface
  (`harvest`, `normalize`, the five `cost` views) and the v0.9.0 overlay
  surface were absent, as was `flow help`. Its Overview also claimed flow
  manages three things and named neither. A reader learning the CLI from that
  file would have concluded `flow cost` did not exist.

  Also documents what `--help` cannot say: the harvest → normalize → cost
  ordering and which views run it for you (`active` and `verdict` do, and only
  for Claude — Codex totals go stale until `flow harvest codex` is run by
  hand); the actual `/clear`-or-`/compact` thresholds; the verdict-file and
  throttle-marker paths, which are what you inspect when an advisory
  misbehaves; and five new failure modes, including the one all three hook
  entry points share — silence by design looks exactly like breakage, so it
  gets a diagnostic order starting at `~/.flow/logs/hook-errors.log`.

- **The CLI reference is now checked against the CLI.** A test asserts every
  documented command resolves, every documented flag is accepted, every
  documented default matches `--help`, every shipped subcommand appears in
  some section, and the output literals the doc quotes as searchable symptoms
  are what the CLI actually prints. It also guards its own parse, so a regex
  that stops matching fails loudly instead of iterating over nothing.

  In `tests/` rather than `scripts/` deliberately: it runs without anyone
  remembering to run it, which is why the doc drifted, and `tests/` is
  excluded from the release roster so a dev-only check does not ship.

## [0.9.0] — 2026-08-11

The overlay release. `~/.flow/user/` was the one authored layer with nothing
behind it — hand-written content in a machine-local directory, no history, no
backup. It gets a git home, a status query, and an advisory that notices when a
session walks away without committing what it just edited.

The convention that advisory enforces was already written down, and that turned
out to be the problem. `FRAMEWORK.md` says the agent editing overlay content
commits it in the same turn; a compaction or a fresh session quietly stopped
honoring it, and nobody found out until the next `doctor` run.

### Added

- **`flow overlay`** — `status` reports the user overlay's version-control
  state on demand; `check --hook` is the engine behind a new advisory that
  catches sessions drifting from the commit-in-the-same-turn convention.
  That convention previously lived only in `FRAMEWORK.md` and auto-memory,
  so a compaction or a fresh session quietly went back to piling up
  uncommitted work, discovered whenever someone happened to run `doctor`.

  `flow-overlay-reminder.sh` registers on **PostToolUse** (the edit, while
  it is fresh) and **UserPromptSubmit** (whatever is still outstanding at
  the next turn boundary), on both runtimes. Not Stop, which is the
  intuitive choice and the wrong one: Stop's stdout reaches the transcript
  rather than the model, which is exactly why `flow-token-verdict.sh` writes
  a file there instead. The nudge arrives one turn later than Stop would
  have, but somewhere the agent can act on it.

  Silent unless the overlay is a repository with something outstanding, so
  it costs nothing for anyone who has not opted in. The prompt-boundary
  advisory re-fires as soon as the outstanding set changes rather than
  waiting out its window, so work piling up behind a throttle does not go
  unmentioned; the edit-time one stays quiet across a burst, since a
  ten-file change should produce one line rather than ten.

- **`cli/hookio.py`** — defensive stdin reading, throttle markers, and the
  swallowed-error breadcrumb log, shared by every runtime hook. Extracted
  from `cost.py` rather than copied, on the reasoning that moved
  `jsonl_watermark` and `session_lookup` out of the collectors. Depends on
  nothing but `paths`, because `UserPromptSubmit` hooks run on every prompt
  and importing the usage store there would put a SQLite import on that path
  for hooks that never touch it.

- **`flow setup user --overlay-repo <url>`** — gives `~/.flow/user/` a git
  home. The overlay is the one authored layer with no repo behind it: the
  framework scaffold lives in this repo, project overlays live in theirs,
  and the user overlay was hand-authored content in a machine-local
  directory with no history and no backup. Three cases, none of which
  discard content: already a repo, report and leave alone (re-pointing a
  remote is deliberate, not a setup side effect); absent or empty, clone
  (the new-machine path); has content but no `.git`, init in place and add
  the remote. A `.gitignore` covering `.env`, `keys/`, `*.pem`, and
  `*.local.*` ships into a fresh overlay so a future credential-bearing
  file can't land by accident. Setup never commits — `FRAMEWORK.md` records
  the convention instead: the agent that edits overlay content commits it
  in the same turn, because the person who owns that content is not the one
  editing it.
- **`flow doctor` reports the overlay's version-control state** — untracked
  (naming the fix), or clean / N uncommitted / N unpushed with the branch.
  It also now reports overlay hooks alongside commands and agents, which it
  had never listed. New module `cli/overlay.py` holds the status query, kept
  out of `diagnostics.py` so `doctor` keeps holding presentation rather than
  git plumbing; a few bounded local git calls, skipped entirely when there is
  no overlay, and it never writes. A failed git call reports `unreadable (git
  error)` rather than a synthesized clean-looking status.

### Changed

- **The overlay advisory hook costs one fewer subprocess per prompt.** It
  reads `git status --porcelain=v2 --branch`, whose header names the upstream
  ref directly, so `config --get remote.origin.url` — ~45ms of process spawn
  on every prompt — is no longer needed to answer "is anything unpushed".
  `overlay_vcs_status` grew a `quick` flag for this; `doctor` and `setup`
  still take the full status and behave exactly as before.

  The hook gives up one distinction in exchange: a repo with a remote
  configured but no upstream set now reads to it the same as a repo with no
  remote at all. Merging those two means the wording has to hold for both, so
  it claims only what the field establishes — *no upstream branch, so nothing
  here is tracked against a remote*. It deliberately does not say the content
  is only on this machine: `git push origin main` without `-u` leaves the
  content on the remote and the branch untracked, and that is the state
  `setup`'s init-in-place path produces. `doctor` still separates the two.

  In that standing-only state the advisory also stops telling the session to
  commit and push. There is nothing dirty and nothing ahead, so there were no
  changes to refer to, and the fix — setting an upstream — pushes the whole
  branch, which is exactly what a session that did not author the repo must
  not run. It now names the condition and leaves it to the repo's owner.

  Porcelain v2 also changes how a rename appears in the dirty list: v1
  reported `old -> new`, v2 reports the new path alone.

## [0.8.0] — 2026-08-10

The usage-tracking release. flow measures what agent sessions cost. It says
when a session is carrying dead weight, in the places you can act on it: the
statusline, the prompt, the workflow commands. It reads transcripts already
on disk. No API calls.

### Added

- **`flow harvest codex` and `flow harvest claude`** — read each harness's
  session transcripts into `~/.flow/usage.db`. Each file resumes from a byte
  watermark. Safe to run repeatedly or on a schedule.

  Both collectors ran against this machine's full corpus during development.
  That corpus contradicted four assumptions the fixtures had passed. Codex
  writes a second copy of the parent's `session_meta` into subagent files.
  One Codex turn spans several token counts. Claude subagent transcripts sit
  in nested `subagents/` directories and carry the parent's session id.
  `INSERT OR IGNORE` swallows every constraint violation, not just duplicate
  keys.

  `flow harvest claude --backfill` replays recorded files, so old sessions
  pick up titles, working directories, and title provenance.

- **`flow normalize`** — projects raw turns into one token convention across
  harnesses. The harnesses disagree about their own numbers. Codex reports
  cached input as a subset of input tokens. Claude's cache buckets are
  disjoint and additive. One shared column would make cross-harness totals
  quietly wrong. So raw records keep each harness's meaning, and the
  normalized layer can be recomputed when a rule changes.

  Schema v4 adds title provenance and a per-session timestamp high-water
  mark. Title records carry no timestamps of their own; the high-water mark
  is what resolves repeated auto-titles to the newest one.

- **`flow cost`** — reads it back out.
  - `summary` — totals by harness and model, plus the most recent Codex
    capacity reading on its own gauge line. A snapshot doesn't sum, so it
    stays out of the totals. It is labeled by the window size actually
    stored: `primary` and `secondary` don't reliably mean what they sound
    like.
  - `sessions` — per-session totals, most recently active first. Capped at
    the 20 most recent. `--limit 0` shows everything.
  - `active` — context percentage, carry above session start, idle time, and
    a `/clear`-or-`/compact` recommendation per live session. Harvests and
    normalizes before answering, so the numbers are current. Replaces
    `token-report --active`, and produced identical results running side by
    side against it on live sessions.
  - `verdict` and `warn` — the engines behind the hooks below. Callable by
    hand for debugging.

- **Post-turn verdict and pre-execution warning hooks, both runtimes.** After
  each turn, a Stop hook judges whether the session should `/clear` or
  `/compact`, then writes the verdict file the Claude statusline already
  reads. Before the next prompt, a UserPromptSubmit hook injects one advisory
  line once carry passes 100K, and again after another 50K of growth.

  Both hooks stay advisory. They print nothing else. They discard their own
  errors, leaving a breadcrumb in `~/.flow/logs/hook-errors.log`. They always
  exit 0, because exit code 2 blocks a Stop or erases a prompt on both
  runtimes. `~/bin/token-report` is retired.

- **`[[codex.hooks]]`** — Codex hook management, at parity with Claude's.
  Manifest entries deploy scripts to `.codex/hooks/` and merge handlers into
  `.codex/hooks.json` under the preserve-unmanaged contract. `config.toml` is
  never touched. Hook scripts must be named `flow-*`; sync rejects anything
  else, because the unmanaged-content protection identifies flow's handlers
  by that marker. The user overlay can add or override hooks for either
  runtime, with scripts from `~/.flow/user/hooks/`.

- **Usage advisory in the workflow commands.** `flow-boot` reports Codex
  capacity and any session the tools flag. `flow-status` reports the current
  session's cost. `flow-plan` and `flow-solution` note cost posture next to
  their recommendations. All of it is informational, stated inline in every
  edit: no advisory line blocks a phase or changes a default, and absent data
  means silence.

- **Agent model routing.** `flow.toml` model tiers map role agents to runtime
  models per target. Generated skills carry a routing table, so commands
  dispatch each role to the right model. `flow doctor` reports the active
  policy and a manual smoke test.

### Changed

- `flow harvest claude --backfill-titles` is now `--backfill`. The same
  replay repairs `cwd` and title provenance, so the old name was too narrow.
- `flow cost sessions` caps at the 20 most recent sessions by default.

### Fixed

- Overlay version-control state is asked of git rather than inferred from a
  `.git` directory on disk. `.git` exists only at a work tree's root, so the
  filesystem test called every committed subdirectory and every symlinked
  overlay untracked — the arrangement that results from keeping the overlay
  inside a larger dotfiles repository. Three further corrections came with
  it: a missing git binary is no longer reported as an untracked overlay
  (with `--overlay-repo` offered as the fix for a broken machine); a
  directory that is inside a repository but gitignored is no longer reported
  as backed up, since `rev-parse` succeeds there while nothing ever gets
  committed; and the unreadable-git case no longer claims `tracked`, because
  with no git to ask, membership is unknown. `doctor` now names the
  repository when the overlay is not its own root.

- Generated skills' "Edit `...`" hint points at a file that exists, for every
  origin and sync mode. User-overlay commands point at `~/.flow/user/...`.
  Framework commands installed at user level point at the scaffold. Project
  mode keeps the `.flow/...` form. The old hint sent every non-project edit
  to a path that wasn't there.
- Dropping a merge-mode file (`.claude/settings.json`, `.codex/hooks.json`)
  from a manifest no longer deletes it. Those files hold your content
  alongside flow's. They are now unmanaged in place.

## [0.7.0] — 2026-08-08

### Added

- **Usage store bootstrap.** `flow setup machine` and `flow update` now create
  and migrate `~/.flow/usage.db`, a SQLite store for harvested harness usage
  data (Claude Code and Codex session transcripts). Two layers: raw turn
  records in each harness's own semantics, and a normalized layer recomputable
  from raw at any time — the split exists because Codex's `cached_input_tokens`
  is a subset of `input_tokens` while Claude's cache buckets are disjoint and
  additive, so a single shared column would make cross-harness totals quietly
  wrong. `flow doctor` reports store state (absent / stale / empty / ok)
  read-only; it never creates or repairs. No collector ships yet — nothing
  writes turns.
- **Capability seed data** at `data/harness_capabilities.json`, describing what
  each harness's transcripts can report (context window, cache TTL semantics,
  session lineage, etc.). Lives at the top level rather than under
  `scaffolds/default/` because `setup_project()` copies everything under
  `scaffolds/default/` into every project's `.flow/` overlay, which would leak
  machine-level seed data into every repo.

### Changed

- **`cli/flow.py` split into eight modules.** It was 1,876 lines holding every
  CLI concern; it is now 224 — argparse declaration and dispatch only.
  `paths.py`, `flowtoml.py`, `fsutil.py`, `render.py`, `sync.py`, `setup.py`,
  `lifecycle.py`, `diagnostics.py` hold everything else, in an acyclic
  dependency graph. See `docs/file-structure.md` for what each module owns.
  Verified as a pure move: of the 67 functions on the prior `flow.py`, 63
  remain code-identical (one intentional deletion of dead code and two
  intentional bug fixes below account for the rest).
- **Release staging validation now resolves imports instead of guessing what
  they are.** The prior check (`CLI_REQUIRED_SIBLINGS`) was a hand-maintained
  tuple naming one required sibling file while `flow.py` actually needed six —
  itself the same forward-compatibility gap the [0.6.1] roster blacklist fixed
  for release *contents*, recurring for release *validation*. The replacement
  reads required sibling names directly out of the staged `flow.py`'s imports,
  transitively. An earlier version of this fix classified every non-stdlib
  import as a required flow module, which would have made any future
  third-party dependency unrecoverable from an older client (the rejecting
  code being the installed code); it was corrected before release to instead
  ask whether each import *resolves* — against the staged tree or the running
  environment — which needs no forecast of what a later release might add.
- **`quality-reviewer` and `security-reviewer` repinned `sonnet` → `opus`.**
  Both sit where a wrong call cascades downstream, matching the rest of the
  agent set.
- **`flow-archive` records framework capability gaps.** A new required output
  section captures what the *framework* was missing during a run — a step done
  by hand that a command should own, a missing standard, an agent role that
  would have fit — distinct from what the work itself left undone. "none
  observed" is required rather than optional, since an omitted section is
  indistinguishable from one never considered.
- **`flow-implement`'s parallel investigation now writes to
  `.flow/runs/<work-id>/research/`** instead of the working directory, and the
  orchestrator is directed to collect the returned file paths rather than
  synthesize from inline summaries alone, which discards the detail those
  files exist to hold.

### Fixed

- **Current Codex standalone-skill discovery.** Codex adapters now generate
  required `name` and `description` frontmatter under `.agents/skills/` while
  retaining `.codex/flow.managed.toml` for Flow's ownership tracking. Existing
  manifests that declare the former `.codex/skills` path migrate on their next
  sync; only previously managed legacy files are removed. Claude generation is
  unchanged.
- **Installer Python selection hardened.** `install-flow.sh` now searches a
  broader, deduplicated set of Python candidates (`FLOW_PYTHON`,
  `FLOW_PYTHON_CANDIDATES`, versioned `python3.1x` on `PATH`, then Homebrew
  prefixes) and rejects anything below the 3.10 floor with a clear error
  instead of failing opaquely later.
- **`desired_claude_outputs` / `desired_codex_outputs` no longer discard the
  managed manifest's own first build.** Each function built the manifest,
  appended the manifest's own entry to the entry list, then rebuilt and
  discarded the first result — harmless (the builder is a pure string
  function) but wasteful. The entry is now appended before the single build.
- **Removed `render_skill` (`cli/render.py`).** Dead code with no callers
  anywhere in the repo, predating this release.

### Why this is 0.7.0 (minor)

Two of the changes above alter runtime-visible behavior for existing users: the
usage store adds a new artifact and a new `doctor` line, and the `flow-archive`
/ `flow-implement` changes alter how agents engage at runtime per this file's
own preamble on `scaffolds/default/` changes. The module split and the staging
fix are internal and would be patch-level on their own.

## [0.6.1] — 2026-05-15

### Changed

- **Release roster is now a blacklist, not a whitelist** (backlog P8 fix). Previously `install-flow.sh` and `cli/flow.py`'s `_populate_release_dir` enumerated specific dirs and files to include (`RELEASE_COPY_DIRS = ("cli", "scaffolds", ...)`, `RELEASE_COPY_FILES = ("README.md", "CHANGELOG.md")`). When a new top-level item was added in version B and a user updated from version A directly to version C, A's whitelist didn't know about the new item, and it was silently omitted from the release — observed concretely when v0.4.5 added `CHANGELOG.md`. The roster now copies every non-dotfile top-level entry **except** the explicit excludes (`tests/`, `install-flow.sh`, `install.sh`, plus the existing recursive-cleanup list for `__pycache__`/`.claude`/`.codex`/`.git`/`*.pyc`/`.DS_Store`). New top-level files added in future versions are picked up automatically by older clients doing the swap.

### Why this is 0.6.1 (patch)

Bug fix. No new behavior visible to existing users (the same set of files lands in a release install today as before this commit — the difference matters for *future* additions, where the blacklist approach silently does the right thing).

### Resolved from backlog

- **P8: Two-phase update for roster changes** — addressed by removing the need for a "two-phase update" entirely: the new blacklist-based roster is forward-compatible, so old clients doing the swap include any new top-level files from the new version without knowing what they are.

## [0.6.0] — 2026-05-15

### Added

- **User-level overlay at `~/.flow/user/`** — personal customizations that survive framework updates. Lets you override the framework's built-in commands and agents, *and* add wholly new ones (your own `/flow-jira-status` and friends) without forking. Resolves backlog P2.
- The overlay mirrors `scaffolds/default/`'s layout:
  ```
  ~/.flow/user/flow.toml     — explicit registration of overrides/additions
  ~/.flow/user/agents/*.md   — overriding or new agents
  ~/.flow/user/commands/*.md — overriding or new commands
  ~/.flow/user/standards/*.md — overriding or new standards (runtime-resolved)
  ~/.flow/user/templates/*.md — overriding or new templates (runtime-resolved)
  ```
- **Merge semantics at sync time** (commands + agents): when `flow sync claude --user` (or `--codex`) runs, the framework's `flow.toml` is loaded and the user's `flow.toml` is layered on top. Entries with the same `name` replace the framework entry (override); new names append (addition). Implemented in `merge_user_overlay()` in `cli/flow.py`. The merged manifest drives adapter generation, and the managed manifest records `~/.flow/user/...` paths so origin is auditable.
- **Runtime resolution convention** (standards + templates): not merged at sync time — referenced by name and resolved at runtime in **most-specific-wins** order: project overlay > user overlay > framework default. Documented in `FRAMEWORK.md` under "Overlay resolution for standards and templates."
- **`flow doctor` reports user overlay state** — lists the overlay's commands and agents if present, or notes "none" if `~/.flow/user/flow.toml` is absent.

### Why this is a minor bump (0.6.0)

This is the second new behavior added to the CLI after v0.5.0's CHANGELOG preview. It changes what `flow sync --user` does: previously framework-only; now framework + user overlay. Existing installs without `~/.flow/user/flow.toml` see identical behavior (regression test confirms). New behavior is fully additive — no breaking change.

### Resolved from backlog

- **P2: User-level overrides via `~/.flow/user/`** — shipped. Standards/templates left as runtime-resolution convention rather than a new generation pipeline, per the c-lite scope decision.

## [0.5.0] — 2026-05-15

### Added

- **`flow update --check` now previews the CHANGELOG section for the available version.** After printing the version comparison, the command fetches `CHANGELOG.md` from the remote at the new tag (via a sparse partial-clone — `--filter=blob:none --no-checkout --sparse` + `sparse-checkout set CHANGELOG.md`, so only the one file is actually downloaded) and prints the `## [<version>]` section. Users now know *what* they'd be updating to, not just that an update exists. Failure to fetch or parse falls back silently — version comparison remains the primary signal.

### Why this is a minor bump (0.5.0 rather than 0.4.6)

The patch trajectory (0.4.x) was about install/update mechanics — getting the scaffolding right. This is the first commit that adds a *new behavior* to the CLI rather than fixing or refining existing behavior. `flow update --check` previously answered "is there an update?"; it now also answers "what's in it?". Different question, different value, hence the minor bump.

## [0.4.5] — 2026-05-15

### Changed

- **`CHANGELOG.md` now ships in the release install roster.** Previously, `flow install --release`, `flow update`, and the bootstrap `install.sh` copied `README.md` but not `CHANGELOG.md` — release-mode users couldn't read their installed framework's version history without going to GitHub. Both `install-flow.sh`'s copy loop and `cli/flow.py`'s `RELEASE_COPY_FILES` updated. Existing release-roster test extended to assert `CHANGELOG.md` lands.

## [0.4.4] — 2026-05-15

### Added

- **Portable bootstrap installer** at the repo root: `install.sh`. Single-command install for consumers — `curl -fsSL https://raw.githubusercontent.com/andyconley/flow/main/install.sh | bash` queries the configured flow remote for the latest semver tag, shallow-clones it to a temporary directory, delegates to `install-flow.sh --release`, and cleans up. No prior cloning required. Resolves backlog P5.
- `FLOW_REPO_URL` env var override for `install.sh` — primarily for tests; lets the installer target a non-default remote.
- `FLOW_VERSION_OVERRIDE` env var support in `install-flow.sh` — lets a caller (the bootstrap installer) pin the exact version label, preserving caller intent even when the cloned commit has multiple tags referencing it.

### Changed

- README "Quick Install (recommended for consumers)" section added at the top of the install documentation. The existing "Local Install" section is now scoped to maintainer/contributor flow.

### Resolved from backlog

- **P5: Single-command portable installer for consumers** — adoption barrier removed.

## [0.4.3] — 2026-05-15

### Added

- **`scripts/regenerate-flow-help.py`** generates the three `flow-help.md` tables (slash commands, CLI commands, agents) from `flow.toml`. Supports `--check` for drift detection — exits 1 with a unified diff if regeneration would change anything.
- `summary` field on each `[[claude.commands]]` and `[[claude.agents]]` entry — the short label rendered in the flow-help tables (distinct from the longer `description` used for skill/agent metadata).
- `[[help.cli_commands]]` array in `flow.toml` — `invocation` + `summary` per CLI command, used to build the CLI-commands table.

### Changed

- `scaffolds/default/commands/flow-help.md` now uses HTML-comment markers around the three generated tables. Hand-editing the tables is no longer supported — edit `flow.toml` and re-run the generator. The phase machine diagram, agent-invocation prose, architecture section, and verification checklist remain hand-maintained.
- `[[claude.commands]]` in `flow.toml` reordered into workflow-narrative sequence (boot → scout → solution → plan → implement → review → archive → resume → status → init-project → help) so registration order matches rendered help-table order.

### Resolved from backlog

- **P6: flow-help.md drift from CLI/agent surfaces** — single source of truth wired up; new test catches forgotten regeneration at PR/CI time.

## [0.4.2] — 2026-05-15

### Fixed

- `flow install --release` no longer leaks a stale `~/.flow/source.old` symlink. Previous behavior: converting from develop mode renamed the develop-mode symlink to `source.old`, and the post-swap cleanup silently failed to delete it because `shutil.rmtree(path, ignore_errors=True)` doesn't follow symlinks. The leftover then caused the next `flow update` to crash with `[Errno 20] Not a directory`. Fix: new `_remove_path()` helper routes symlinks/files through `os.unlink()` and uses `shutil.rmtree()` only for real directories. All install/update cleanup call sites updated.

## [0.4.1] — 2026-05-15

### Changed

- **Engagement-discipline hardening across the gated workflow.** `flow-solution`, `flow-plan`, `flow-implement`, `flow-review`, and the `solution-architect` agent now include `<HARD-GATE>` blocks at the top that prevent the agent from producing structured output until the engineer has confirmed a restated problem and explicit unknowns. Adopts the pattern from the superpowers `brainstorming` skill without taking a dependency.
- **`flow-solution` and `flow-plan` restructured into three explicit phases** (Engagement → Solutioning/Shaping → Capture) with a hard checkpoint between Phase 1 and Phase 2. The "Always emit the structured output" instruction moved under the Capture phase so it no longer competes with the engagement-first discipline.
- **`flow-implement` Phase 1 (Requirements)** now requires a user-facing check-in before proceeding to current-state inspection. Ambiguities must be surfaced to the engineer and resolved or explicitly waived; "I confirmed it myself" is not enough.
- **`flow-review` Verdict** now requires explicit comprehension of both the changed artifacts and the original plan/acceptance criteria before producing a judgment.

## [0.4.0] — 2026-05-15

### Added

- **Two-mode install.** `install-flow.sh --develop` (default, symlink to clone — current behavior preserved) and `install-flow.sh --release` (real copied directory, version-stamped via `git describe`). Both modes share the `~/.flow/source/` path contract so all downstream code (sync, managed manifests, hook commands) is mode-agnostic. Excludes `.git/`, `tests/`, `install-flow.sh`, `__pycache__/` from the release copy.
- **`flow update [--check] [--resync] [--remote URL]`.** Atomic version rollforward for release-mode installs. Fetches the latest semver tag from the configured remote (`https://github.com/andyconley/flow.git` by default), stages the new tree, validates it, then atomically renames into place. `--resync` runs `flow sync claude --user && flow sync codex --user` after applying. Develop mode prints manual pull-and-resync instructions instead.
- **`flow install --release`** converts a develop install to a release install in place. The develop-mode clone is **not** deleted — the user controls its lifecycle.
- **`flow install --develop <clone-path>`** converts a release install to a develop install symlinked at the given clone.
- **Install metadata in `~/.flow/config.toml`.** New `[install]` section records `mode`, `version` (release), `source_target` (develop), `remote` (release), and `installed_at` timestamp.
- **`flow doctor` install section.** Reports mode (develop/release), version or source-target as applicable, installed_at, and how to query for updates.
- **Conventional Commits adopted as a declared upstream dependency.** Flow-authored standard at `standards/git-commits.md` cites a verbatim vendored mirror at `standards/vendor/conventional-commits-1.0.0.md`, pinned to upstream commit `7d293dc59e88abc8ce6c6698344d4da518ff3f27` with MIT license preserved. Declared in `flow.toml` under `[standards.git-commits]`. Maintainer refresh script at `scripts/refresh-conventional-commits.py`. Cited by `lead-developer.md`, `quality-reviewer.md`, `flow-implement.md`, and `flow-scout.md` so commit messages are governed by the standard at every commit-writing step.
- **Solutioning workflow.** New `/flow-solution` slash command (optional pre-plan step for option exploration), new `solution-architect` agent (consultative architect for engineers translating approved requirements into a technical design), three new standards (`solutioning-criteria.md`, `solutioning-decisions.md`, `solutioning-risks.md`), and a `spike-template.md` (Form A smallest-viable / Form B full / Investigation variants).

### Changed

- `flow help` (and `/flow-help`) reflects the additions: lists `flow install`, `flow update`, `/flow-solution`, and `solution-architect`. Agent count bumped from 12 → 13. Phase machine diagram shows `[solution]` as an optional pre-plan step.
- `flow doctor` source-of-truth language: "machine, install, user-level, and project-level state."
- Test runner clears `FORCE_COLOR` and sets `NO_COLOR=1` so assertions on plain-text CLI output are stable under Python 3.14's colored argparse help.

### Resolved from backlog

- **P4: Framework update workflow for an installed user-level surface** — `flow update` ships this. Detection-by-doctor is partial (`flow update --check` is the query path; `flow doctor` doesn't auto-fetch to avoid surprise network calls).

## Earlier history

Commits before `v0.4.0` predate the CHANGELOG. The git log is the authoritative record for those.

[0.11.0]: https://github.com/andyconley/flow/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/andyconley/flow/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/andyconley/flow/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/andyconley/flow/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/andyconley/flow/compare/v0.6.2...v0.7.0
[0.6.2]: https://github.com/andyconley/flow/compare/v0.6.1...v0.6.2
[0.6.1]: https://github.com/andyconley/flow/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/andyconley/flow/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/andyconley/flow/compare/v0.4.5...v0.5.0
[0.4.5]: https://github.com/andyconley/flow/compare/v0.4.4...v0.4.5
[0.4.4]: https://github.com/andyconley/flow/compare/v0.4.3...v0.4.4
[0.4.3]: https://github.com/andyconley/flow/compare/v0.4.2...v0.4.3
[0.4.2]: https://github.com/andyconley/flow/compare/v0.4.1...v0.4.2
[0.4.1]: https://github.com/andyconley/flow/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/andyconley/flow/releases/tag/v0.4.0
