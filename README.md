# Turan Official Plugin Registry

Curated metadata for Turan's Discover screen. This repository does not host plugin binaries or execute plugins. Packages come from public GitHub Releases using the `turan-release.json` format documented in the Turan plugin guide.

## Publish

The repository is [`turanapp/registry`](https://github.com/turanapp/registry), with `main` as its default branch. Enable GitHub Pages with **GitHub Actions** as its source. The included workflow validates the catalog and publishes only `registry.json` on main pushes or manual dispatch.

The app's configured endpoint is **https://turanapp.github.io/registry/registry.json**. If the repository or Pages domain changes, update Turan's `src/plugin_install.rs::REGISTRY_URL` before distributing the app. The included Pages workflow publishes that endpoint; its latest successful deployment is visible in GitHub Actions.

## Add or release an official plugin

1. Review the publisher, native executable, manifest, declared access and supported Mac architectures. A listing is a curation decision, not an OS sandbox.
2. Set `id`, `name`, `description` and a canonical HTTPS GitHub repository URL in `registry.json`.
3. Publish a stable SemVer tag with `turan-release.json` and the architecture ZIP assets. The metadata's manifest ID must match this catalog entry. Release metadata includes package size and SHA-256 for every target.
4. Set `available` to `true` after verifying that the repository and compatible release assets exist. A false entry is visible as “Not released yet” and cannot be installed from Discover.
5. Run `python3 scripts/validate.py` and submit the catalog change for review.

DeepSeek is distributed from [`turanapp/deepseek-plugin`](https://github.com/turanapp/deepseek-plugin). Version [v0.2.0](https://github.com/turanapp/deepseek-plugin/releases/tag/v0.2.0) is available for Apple Silicon Macs. Its metadata, package size, SHA-256 and bundled manifest were verified before enabling the listing. Future entries must remain unavailable until the same checks pass. Package URLs and checksums are resolved from the actual release, not invented in the registry.

Third-party plugins do not need a registry entry. Users add their repository URL directly in Turan and explicitly review installation and updates. The application checks stable releases every six hours while running and on manual request; it does not install updates automatically.

## Validation

```sh
python3 scripts/validate.py
```

Checks are local, require only Python 3, and make no network requests. MIT licensed; see LICENSE.

Homebrew is distributed from [`turanapp/brew-plugin`](https://github.com/turanapp/brew-plugin). Version [v0.1.0](https://github.com/turanapp/brew-plugin/releases/tag/v0.1.0) supports Apple Silicon Macs. Published ZIP size, SHA-256, executable permissions and bundled manifest were verified before enabling this listing. Homebrew must already be installed; the plugin links to brew.sh for manual setup.


Bitwarden sources are published at [`turanapp/bitwarden-plugin`](https://github.com/turanapp/bitwarden-plugin).
The catalog entry remains unavailable. Installation also
requires the secure host changes in Turan development commit `2c61370`, which
are absent from the published Turan v0.4.0 release. Do not enable this entry until
the public source repository exists, a compatible Turan build is released, and
the plugin's stable release metadata and packages have passed the verification
steps above.
