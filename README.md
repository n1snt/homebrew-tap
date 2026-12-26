# Homebrew tap for Retto

Install [Retto](https://github.com/n1snt/retto) on Apple Silicon or Intel (macOS 14+). Review the [cask](Casks/retto.rb) before trusting it. Skip the trust step on older Homebrew versions without `brew trust`.

```sh
brew tap n1snt/tap
brew trust --cask n1snt/tap/retto
brew install --cask n1snt/tap/retto
```

Don't install over a manually managed copy. The app is ad-hoc signed, not notarized. See the [installation notes](https://github.com/n1snt/retto#get-started) for Accessibility and source builds.

```sh
brew update
brew upgrade --cask n1snt/tap/retto
```

## Updates

The Update Retto workflow checks GitHub's latest stable release hourly and can also be run manually. It verifies both ZIPs, the cask and checksums against GitHub's asset digests, then compares the recipe with a reviewed template. It only commits a newer version. No cross-repository write token is needed.

If the recipe format changes, review the diff before updating `scripts/retto.rb.in`. GitHub may pause scheduled workflows after 60 days of repository inactivity. Re-enable the workflow in Actions and run it manually if needed.
