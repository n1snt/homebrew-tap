cask "retto" do
  version "0.1.0"
  arch arm: "arm64", intel: "x86_64"
  sha256 arm: "f2ee2968b9e25949784f70748ca408cf21c086298fa627d7d0614dab0e40362c", intel: "81b5c4098b7cfbf18a707849853064db71b3bdc555db3fb6cc67ee3c588ba723"

  url "https://github.com/n1snt/retto/releases/download/v#{version}/Retto-#{version}-macOS-#{arch}.zip"
  name "Retto"
  desc "Keyboard-driven window tiling with configurable gaps and animations"
  homepage "https://github.com/n1snt/retto"

  depends_on macos: :sonoma

  app "Retto.app"
  binary "#{appdir}/Retto.app/Contents/MacOS/retto"
end
